import streamlit as st
import plotly.express as px
from src.style import set_page, header
from src.data import load_data
from src.filters import sidebar_filters, apply_filters
from src.charts import heatmap_corr, scatter_explain

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()
f = sidebar_filters(df)
dff = apply_filters(df, f)

header("🧪 污染物结构与相关性", "构成概览 / 相关性矩阵 / 解释型散点")

if dff.empty:
    st.warning("当前筛选条件下无数据。")
    st.stop()

polls = ["AQI指数", "PM2.5", "PM10", "二氧化氮", "二氧化硫", "一氧化碳", "臭氧"]

# A 构成概览：标准化堆叠面积（近似表达结构变化）
d = dff.dropna(subset=["日期"]).copy()
d2 = d[["日期", "城市名称"] + polls].dropna()
# 只画单城更清晰
if len(f["cities"]) != 1:
    st.info("建议在侧边栏选择“单选城市”，结构图更清晰。当前将仅取第一座城市展示。")
    city = (f["cities"][0] if f["cities"] else d2["城市名称"].iloc[0])
else:
    city = f["cities"][0]
d2 = d2[d2["城市名称"] == city].sort_values("日期")

# 标准化
for c in polls:
    mx = d2[c].max()
    if mx and mx > 0:
        d2[c] = d2[c] / mx

area = px.area(d2, x="日期", y=["PM2.5", "PM10", "二氧化氮", "二氧化硫", "一氧化碳", "臭氧"],
               title=f"{city} 污染物相对强度（各列按最大值归一化）")
area.update_layout(height=380, margin=dict(l=10, r=10, t=50, b=10))
st.plotly_chart(area, use_container_width=True)

bar = px.bar(d2[["PM2.5","PM10","二氧化氮","二氧化硫","一氧化碳","臭氧"]].mean().reset_index(),
             x="index", y=0, title=f"{city} 污染物均值（归一化后）")
bar.update_layout(height=320, margin=dict(l=10, r=10, t=50, b=10))
st.plotly_chart(bar, use_container_width=True)

# B 相关性矩阵（Pearson/Spearman）
method = st.radio("相关性方法", ["pearson", "spearman"], horizontal=True)
st.plotly_chart(heatmap_corr(dff, cols=polls, method=method, title=f"相关性矩阵（{method}）"), use_container_width=True)

# C 解释型散点（可切X）
x = st.selectbox("选择 X 轴污染物", ["PM2.5","PM10","二氧化氮","二氧化硫","一氧化碳","臭氧"])
st.plotly_chart(scatter_explain(dff, x=x, y="AQI指数", color="月", title=f"{x} vs AQI（按月着色）"), use_container_width=True)
