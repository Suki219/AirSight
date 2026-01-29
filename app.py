import streamlit as st
from src.style import set_page
from src.data import load_data

set_page()

@st.cache_data(show_spinner=False)
def cached_data():
    return load_data("./data/data.csv")

df = cached_data()

st.sidebar.success("已加载全部数据 ✅")
st.title("🌫️ 空气质量分析系统")
st.caption("从左侧选择页面开始探索：总览、原始数据、趋势、对比、相关性、日历异常")

st.markdown("### 数据概览")

# 排除特定的列
columns_to_exclude = ['年', '月', '日', '周', '月名']  
df_filtered = df.drop(columns=columns_to_exclude)
st.dataframe(df_filtered, use_container_width=True)

st.info("请在左侧 Pages 中进入各功能页面。")

# streamlit run app.py

