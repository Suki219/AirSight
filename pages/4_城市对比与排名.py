import streamlit as st
from src.style import set_page, header
from src.data import load_data
from src.filters import sidebar_filters, apply_filters
from src.charts import bar_city_rank, radar_city, line_time

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()
f = sidebar_filters(df)
dff = apply_filters(df, f)

header("🏙️ 城市对比与排名", "排行榜 / 多城市对比趋势 / 综合雷达")

if dff.empty:
    st.warning("当前筛选条件下无数据。")
    st.stop()

metric = f["metric"]
topn = f["rank_topn"]

# A 排行榜
st.plotly_chart(bar_city_rank(dff, metric=metric, topn=topn), use_container_width=True)

# B 多城市对比趋势（强交互）
cities_all = sorted(df["城市名称"].unique().tolist())
default_multi = f["cities"] if len(f["cities"]) >= 2 else cities_all[:3]
sel = st.multiselect("选择对比城市（多选）", cities_all, default=default_multi)
dd = dff[dff["城市名称"].isin(sel)] if sel else dff

st.plotly_chart(line_time(dd, y=metric, title=f"{metric} 多城市对比趋势"), use_container_width=True)

# C 雷达图（综合能力）
# st.plotly_chart(radar_city(dff, cities=sel[:6] if sel else cities_all[:6]), use_container_width=True)
st.plotly_chart(radar_city(dff, cities=sel if sel else cities_all), use_container_width=True)
