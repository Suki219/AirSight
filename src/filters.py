from __future__ import annotations
import streamlit as st
import pandas as pd
from datetime import date, timedelta

POLLUTANTS = ["AQI指数", "PM2.5", "PM10", "二氧化氮", "二氧化硫", "一氧化碳", "臭氧"]

def init_state():
    defaults = {
        "city_mode": "单选",
        "cities": [],
        "date_mode": "自定义",
        "date_start": None,
        "date_end": None,
        "metric": "AQI指数",
        "level_filter": [],
        "rank_topn": 9,
        "agg_how": "mean",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def sidebar_filters(df: pd.DataFrame) -> dict:
    init_state()

    st.sidebar.markdown("## 🔎 全局筛选器")
    cities = sorted(df["城市名称"].dropna().unique().tolist())
    min_d = df["日期"].min().date()
    max_d = df["日期"].max().date()

    # 当前筛选摘要
    with st.sidebar.container(border=True):
        st.markdown("**当前条件**")
        st.caption(
            f"日期：{st.session_state.get('date_start') or min_d} ~ {st.session_state.get('date_end') or max_d}\n\n"
                 f"指标：{st.session_state['metric']}"
        )

    st.sidebar.radio("城市选择模式", ["单选", "多选"], key="city_mode", horizontal=True)

    if st.session_state["city_mode"] == "单选":
        default_city = st.session_state["cities"][0] if st.session_state["cities"] else (cities[0] if cities else None)
        c = st.sidebar.selectbox("城市", cities, index=(cities.index(default_city) if default_city in cities else 0))
        st.session_state["cities"] = [c] if c else []
    else:
        st.session_state["cities"] = st.sidebar.multiselect("城市（多选）", cities, default=st.session_state["cities"])

    st.sidebar.selectbox("指标", POLLUTANTS, key="metric")
    st.sidebar.selectbox("聚合方式（用于趋势页）", ["mean", "median", "p90"], key="agg_how")

    st.sidebar.selectbox("时间范围", ["近 30 天", "近 90 天", "今年", "自定义"], key="date_mode")
    if st.session_state["date_mode"] == "近30天":
        st.session_state["date_end"] = max_d
        st.session_state["date_start"] = max_d - timedelta(days=29)
    elif st.session_state["date_mode"] == "近90天":
        st.session_state["date_end"] = max_d
        st.session_state["date_start"] = max_d - timedelta(days=89)
    elif st.session_state["date_mode"] == "今年":
        st.session_state["date_start"] = date(max_d.year, 1, 1)
        st.session_state["date_end"] = max_d
    else:
        st.session_state["date_start"] = st.sidebar.date_input("开始日期", value=st.session_state["date_start"] or min_d, min_value=min_d, max_value=max_d)
        st.session_state["date_end"] = st.sidebar.date_input("结束日期", value=st.session_state["date_end"] or max_d, min_value=min_d, max_value=max_d)

    # 质量等级筛选
    level_options = [x for x in df["质量等级"].cat.categories.tolist()] if hasattr(df["质量等级"], "cat") else sorted(df["质量等级"].dropna().unique().tolist())
    st.session_state["level_filter"] = st.sidebar.multiselect("质量等级", level_options, default=st.session_state["level_filter"])

    st.sidebar.number_input("排名 Top N（用于排名页）", min_value=3, max_value=50, step=1, key="rank_topn")

    # 重置
    if st.sidebar.button("♻️ 重置筛选", use_container_width=True):
        for k in list(st.session_state.keys()):
            if k in ["city_mode", "cities", "date_mode", "date_start", "date_end", "metric", "level_filter", "rank_topn", "agg_how"]:
                del st.session_state[k]
        st.rerun()

    return {
        "cities": st.session_state["cities"],
        "date_start": pd.to_datetime(st.session_state["date_start"]),
        "date_end": pd.to_datetime(st.session_state["date_end"]),
        "metric": st.session_state["metric"],
        "levels": st.session_state["level_filter"],
        "rank_topn": st.session_state["rank_topn"],
        "agg_how": st.session_state["agg_how"],
    }

def apply_filters(df: pd.DataFrame, f: dict) -> pd.DataFrame:
    if df.empty:
        return df

    out = df.copy()
    if f["cities"]:
        out = out[out["城市名称"].isin(f["cities"])]

    out = out[(out["日期"] >= f["date_start"]) & (out["日期"] <= f["date_end"])]

    if f["levels"]:
        out = out[out["质量等级"].isin(f["levels"])]

    return out
