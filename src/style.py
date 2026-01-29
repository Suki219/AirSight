import streamlit as st

def set_page():
    st.set_page_config(
        page_title="空气质量分析平台",
        page_icon="🌫️",
        layout="wide",
        initial_sidebar_state="expanded",
    )

def header(title: str, subtitle: str = ""):
    left, right = st.columns([3, 2])
    with left:
        st.title(title)
        if subtitle:
            st.caption(subtitle)
    with right:
        # c1, c2, c3 = st.columns(3)
        # c1.button("📄 下载报告", use_container_width=True, disabled=True)
        # c2.button("⬇️ 导出数据", use_container_width=True, disabled=True)
        # c3.button("🔗 分享链接", use_container_width=True, disabled=True)
        pass
