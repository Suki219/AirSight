from __future__ import annotations
import pandas as pd
import numpy as np

COLS = [
    "城市名称", "日期", "AQI指数", "质量等级", "当天AQI排名",
    "PM2.5", "PM10", "二氧化氮", "二氧化硫", "一氧化碳", "臭氧"
]

LEVEL_ORDER = ["优", "良", "轻度污染", "中度污染", "重度污染", "严重污染"]

def _coerce_numeric(df: pd.DataFrame) -> pd.DataFrame:
    num_cols = ["AQI指数", "当天AQI排名", "PM2.5", "PM10", "二氧化氮", "二氧化硫", "一氧化碳", "臭氧"]
    for c in num_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

def load_data(path: str = "./data/data.csv") -> pd.DataFrame:
    """
    CSV 无表头：按固定列顺序读入
    """
    df = pd.read_csv(path, header=None, names=COLS, encoding="utf-8")
    df["日期"] = pd.to_datetime(df["日期"], errors="coerce")
    df = _coerce_numeric(df)

    # 基本清洗: 去掉无日期/无城市
    df = df.dropna(subset=["城市名称", "日期"]).copy()

    # 质量等级设为有序类别
    df["质量等级"] = df["质量等级"].astype(str).str.strip()
    df["质量等级"] = pd.Categorical(df["质量等级"], categories=LEVEL_ORDER, ordered=True)

    # 衍生字段
    df["年"] = df["日期"].dt.year
    df["月"] = df["日期"].dt.month
    df["日"] = df["日期"].dt.day
    df["周"] = df["日期"].dt.isocalendar().week.astype(int)
    df["星期"] = df["日期"].dt.day_name()
    df["月名"] = df["日期"].dt.strftime("%Y-%m")

    # 处理明显异常
    df.loc[df["AQI指数"] < 0, "AQI指数"] = np.nan

    return df
