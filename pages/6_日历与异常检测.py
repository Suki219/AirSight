import streamlit as st
import pandas as pd
from src.style import set_page, header
from src.data import load_data
from src.filters import sidebar_filters, apply_filters
from src.charts import calendar_heatmap, anomaly_table, window_compare_figure

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()
f = sidebar_filters(df)
dff = apply_filters(df, f)

header("🗓️ 日历热力图 & 异常检测", "GitHub 风格日历 + 自动找异常 + 窗口对比")

if dff.empty:
    st.warning("当前筛选条件下无数据。")
    st.stop()

metric = f["metric"]
years = sorted(dff["年"].unique().tolist())
year = st.selectbox("选择年份", years, index=len(years)-1)

st.plotly_chart(calendar_heatmap(dff, year=year, metric=metric), use_container_width=True)

st.markdown("### 🚨 异常点检测（rolling mean + k*std）")
c1, c2, c3 = st.columns(3)
with c1:
    window = st.slider("窗口大小（天）", 7, 60, 14, step=1)
with c2:
    k = st.slider("k 值（越大越保守）", 1.0, 4.0, 2.5, step=0.1)
with c3:
    days = st.slider("窗口对比范围（±天）", 3, 21, 7, step=1)

anom = anomaly_table(dff, metric=metric, window=window, k=k)
if anom.empty:
    st.info("未检测到异常点（可调小 k 或调整时间范围/城市）。")
    st.stop()

st.dataframe(anom, use_container_width=True, height=260)

pick = st.selectbox("选择一个异常日期进行窗口对比", anom["日期"].dt.date.tolist())
center = pd.to_datetime(pick)
st.plotly_chart(window_compare_figure(dff, center_date=center, metric=metric, days=days), use_container_width=True)

# 当日详情面板
detail = dff[dff["日期"].dt.date == pick].sort_values("城市名称")
with st.container(border=True):
    st.markdown("#### 当日详情")
    st.dataframe(detail[["城市名称","日期","AQI指数","质量等级","当天AQI排名","PM2.5","PM10","二氧化氮","二氧化硫","一氧化碳","臭氧"]], use_container_width=True)
