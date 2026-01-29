import streamlit as st
from src.style import set_page, header
from src.data import load_data
from src.filters import sidebar_filters, apply_filters
from src.charts import scatter_explain

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()
f = sidebar_filters(df)
dff = apply_filters(df, f)

header("🔎 原始数据浏览器", "筛选 / 排序 / 搜索 / 导出 / 详情获取")

if dff.empty:
    st.warning("当前筛选条件下无数据。")
    st.stop()

# 顶部工具条（局部额外筛选）
t1, t2, t3, t4 = st.columns([2, 2, 2, 3])
with t1:
    year = st.selectbox("年", ["全部"] + sorted(dff["年"].unique().tolist()))
with t2:
    month = st.selectbox("月", ["全部"] + sorted(dff["月"].unique().tolist()))
with t3:
    aqi_range = st.slider("AQI 范围", 0, 400, (0, 300))
with t4:
    kw = st.text_input("搜索（日期/城市/等级）", value="")

dd = dff.copy()
if year != "全部":
    dd = dd[dd["年"] == year]
if month != "全部":
    dd = dd[dd["月"] == month]
dd = dd[(dd["AQI指数"].fillna(-1) >= aqi_range[0]) & (dd["AQI指数"].fillna(-1) <= aqi_range[1])]

if kw.strip():
    kw2 = kw.strip()
    mask = (
        dd["城市名称"].astype(str).str.contains(kw2, case=False, na=False)
        | dd["质量等级"].astype(str).str.contains(kw2, case=False, na=False)
        | dd["日期"].astype(str).str.contains(kw2, case=False, na=False)
    )
    dd = dd[mask]

st.markdown("### 数据表（点击列头可排序）")
st.dataframe(
    dd.sort_values("日期", ascending=False),
    use_container_width=True,
    height=420
)

# 详情钻取：选日期查看当日污染物
st.markdown("### 当日详情")
pick_date = st.selectbox("选择日期查看详情", sorted(dd["日期"].dt.date.unique().tolist(), reverse=True)[:200])
detail = dd[dd["日期"].dt.date == pick_date].sort_values("城市名称")
st.dataframe(detail[["城市名称","日期","AQI指数","质量等级","当天AQI排名","PM2.5","PM10","二氧化氮","二氧化硫","一氧化碳","臭氧"]], use_container_width=True)

# 导出当前筛选数据
sorted_dd = dd.sort_values("日期", ascending=False)  # 与显示保持一致的排序
csv = sorted_dd.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ 导出当前筛选结果 CSV", data=csv, file_name="filtered_air_quality.csv", mime="text/csv")

# 额外交互图
st.markdown("### 污染物与 AQI 关系探索")
pollutant_options = ["PM2.5", "PM10", "二氧化氮", "二氧化硫", "一氧化碳", "臭氧"]
selected_pollutant = st.selectbox("选择要分析的污染物:", pollutant_options)
st.plotly_chart(scatter_explain(dd, x=selected_pollutant, y="AQI指数", color="月", title=f"{selected_pollutant} vs AQI（hover + 选择）"), use_container_width=True)
# st.plotly_chart(scatter_explain(dd, x="PM2.5", y="AQI指数", color="月", title="PM2.5 vs AQI（hover + 选择）"), use_container_width=True)
