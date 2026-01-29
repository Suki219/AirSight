import streamlit as st
from src.style import set_page, header
from src.data import load_data
from src.filters import sidebar_filters, apply_filters
from src.charts import seasonal_heatmap, box_by_month, bar_by_weekday
import plotly.express as px

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()
f = sidebar_filters(df)
dff = apply_filters(df, f)

header("📈 趋势与季节性", "年际变化 / 月度季节性 / 周内规律")

if dff.empty:
    st.warning("当前筛选条件下无数据。")
    st.stop()

metric = f["metric"]
agg_how = f["agg_how"]

# A 年度趋势：按月聚合，并按年叠加
d = dff.dropna(subset=[metric]).copy()
d["year"] = d["日期"].dt.year
d["month"] = d["日期"].dt.month
g = d.groupby(["year", "month"], as_index=False)[metric].mean() if agg_how == "mean" else \
    d.groupby(["year", "month"], as_index=False)[metric].median() if agg_how == "median" else \
    d.groupby(["year", "month"], as_index=False)[metric].quantile(0.9)
g["ym"] = g["year"].astype(str) + "-" + g["month"].astype(str).str.zfill(2) + "-01"

fig1 = px.line(g, x="month", y=metric, color="year", markers=True,
               title=f"{metric} 年度季节曲线（每年一条线）")
fig1.update_layout(height=380, margin=dict(l=10, r=10, t=50, b=10))
st.plotly_chart(fig1, use_container_width=True)

# B 季节性热力图
st.plotly_chart(seasonal_heatmap(dff, metric=metric, title=f"季节性热力图（{metric}）"), use_container_width=True)

# C 周期拆解：箱线 + 星期柱状
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(box_by_month(dff, metric=metric), use_container_width=True)
with c2:
    st.plotly_chart(bar_by_weekday(dff, metric=metric), use_container_width=True)
