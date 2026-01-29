import streamlit as st
from src.style import set_page, header
from src.data import load_data
from src.filters import sidebar_filters, apply_filters
from src.metrics import kpi_summary, period_compare, insights
from src.charts import line_time, donut_level

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()
f = sidebar_filters(df)
dff = apply_filters(df, f)

header("📊 总览 Dashboard", "KPI + 趋势 + 分布 + 洞察")

if dff.empty:
    st.warning("当前筛选条件下无数据。")
    st.stop()

kpi = kpi_summary(dff)
chg = period_compare(dff)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("平均 AQI", f"{kpi.get('avg_aqi', 0):.0f}")
c2.metric("优良天数占比", f"{kpi.get('good_ratio', 0)*100:.1f}%")
c3.metric("最差一天", f"{kpi.get('worst_day')}", f"AQI {kpi.get('worst_val', 0):.0f}", delta_color="inverse")
c4.metric("AQI 波动度(Std)", f"{kpi.get('std_aqi', 0):.1f}")
if chg is None:
    c5.metric("环比变化（均值）", "—")
else:
    c5.metric("环比变化（均值）", f"{chg*100:.1f}%")

left, right = st.columns([2, 1], gap="large")
with left:
    st.plotly_chart(line_time(dff, y="AQI指数", title="AQI 时间序列（可缩放 / hover / 图例开关）"), use_container_width=True)
with right:
    st.plotly_chart(donut_level(dff, title="质量等级分布"), use_container_width=True)

st.markdown("### 💡 洞察")
cols = st.columns(3)
ins = insights(dff)
for i, text in enumerate(ins):
    with cols[i % 3]:
        with st.container(border=True, height=80):
            st.markdown(text)

with st.container(border=True):
    st.markdown("### ⚠️ 近期风险提示")
    latest_date = dff['日期'].max().strftime('%Y 年 %m 月 %d 日')
    st.write(f"截止到 {latest_date}，过去 14 天内出现 **AQI > 150** 的天数：**{kpi.get('risk_cnt_14d', 0)}**")
