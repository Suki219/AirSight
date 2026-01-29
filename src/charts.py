from __future__ import annotations
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

LEVEL_COLOR_MAP = {
    "优": "#2ecc71",
    "良": "#27ae60",
    "轻度污染": "#f1c40f",
    "中度污染": "#e67e22",
    "重度污染": "#e74c3c",
    "严重污染": "#8e44ad",
}

def line_time(df: pd.DataFrame, y: str = "AQI指数", title: str = "") -> go.Figure:
    d = df.dropna(subset=["日期", y]).sort_values("日期")
    fig = px.line(d, x="日期", y=y, color="城市名称", markers=False, title=title)
    fig.update_layout(height=400, margin=dict(l=10, r=10, t=50, b=20))
    fig.update_xaxes(rangeslider_visible=True)
    return fig

def donut_level(df: pd.DataFrame, title: str = "质量等级分布") -> go.Figure:
    d = df.dropna(subset=["质量等级"]).copy()
    c = d["质量等级"].value_counts().reset_index()
    c.columns = ["质量等级", "天数"]
    fig = px.pie(c, names="质量等级", values="天数", hole=0.55, title=title)
    fig.update_layout(height=400, margin=dict(l=10, r=10, t=50, b=20))
    return fig

def bar_city_rank(df: pd.DataFrame, metric: str, topn: int = 9, title: str = "") -> go.Figure:
    d = df.dropna(subset=[metric]).copy()
    g = d.groupby("城市名称")[metric].mean().sort_values()
    g = g.head(topn) if topn else g
    out = g.reset_index()
    out.columns = ["城市名称", "均值"]
    fig = px.bar(out, x="均值", y="城市名称", orientation="h", title=title or f"城市 {metric} 均值排行（越低越好）")
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def heatmap_corr(df: pd.DataFrame, cols: list[str], method: str = "pearson", title: str = "相关性矩阵") -> go.Figure:
    d = df[cols].copy()
    corr = d.corr(method=method)
    # fig = px.imshow(corr, text_auto=".2f", title=title)
    fig = px.imshow(corr, text_auto=".2f", title=title, color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
    fig.update_layout(height=520, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def scatter_explain(df: pd.DataFrame, x: str, y: str = "AQI指数", color: str = "月", title: str = "") -> go.Figure:
    d = df.dropna(subset=[x, y]).copy()
    fig = px.scatter(
        d, x=x, y=y, color=color,
        hover_data=["日期", "城市名称", "质量等级", "当天AQI排名"],
        title=title or f"{x} vs {y}"
    )
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def seasonal_heatmap(df: pd.DataFrame, metric: str = "AQI指数", title: str = "季节性热力图") -> go.Figure:
    d = df.dropna(subset=[metric]).copy()
    pivot = d.pivot_table(index="年", columns="月", values=metric, aggfunc="mean")
    fig = px.imshow(pivot, text_auto=".0f", aspect="auto", title=title)
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def box_by_month(df: pd.DataFrame, metric: str = "AQI指数") -> go.Figure:
    d = df.dropna(subset=[metric]).copy()
    fig = px.box(d, x="月", y=metric, points="outliers", title=f"{metric} 按月分布（箱线图）")
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def bar_by_weekday(df: pd.DataFrame, metric: str = "AQI指数") -> go.Figure:
    d = df.dropna(subset=[metric]).copy()
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    g = d.groupby("星期")[metric].mean().reindex(order)
    out = g.reset_index()
    fig = px.bar(out, x="星期", y=metric, title=f"{metric} 按星期分布（均值）")
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def radar_city(df: pd.DataFrame, cities: list[str]) -> go.Figure:
    """
    指标：AQI均值(低好)、优良占比(高好)、波动度std(低好)、污染天数(低好)、臭氧均值(低好/按展示)
    这里统一做 越高越好 的归一化得分，便于雷达展示。
    """
    if df.empty or not cities:
        return go.Figure()

    d = df[df["城市名称"].isin(cities)].copy()

    rows = []
    for c in cities:
        x = d[d["城市名称"] == c].dropna(subset=["AQI指数"])
        if x.empty:
            continue
        aqi_mean = x["AQI指数"].mean()
        good_ratio = (x["质量等级"].isin(["优", "良"]).mean()) if "质量等级" in x.columns else np.nan
        std = x["AQI指数"].std(ddof=1) if len(x) > 1 else 0.0
        polluted_days = int((x["AQI指数"] > 100).sum())  # 可调整阈值
        o3_mean = x["臭氧"].mean() if "臭氧" in x.columns else np.nan
        rows.append([c, aqi_mean, good_ratio, std, polluted_days, o3_mean])

    cols = ["城市名称", "AQI均值", "优良占比", "波动度", "污染天数", "臭氧均值"]
    m = pd.DataFrame(rows, columns=cols).set_index("城市名称")

    # 归一化为 0-1，并把 越低越好 的反向
    score = pd.DataFrame(index=m.index)
    score["AQI均值"] = 1 - (m["AQI均值"] - m["AQI均值"].min()) / (m["AQI均值"].max() - m["AQI均值"].min() + 1e-9)
    score["优良占比"] = (m["优良占比"] - m["优良占比"].min()) / (m["优良占比"].max() - m["优良占比"].min() + 1e-9)
    score["波动度"] = 1 - (m["波动度"] - m["波动度"].min()) / (m["波动度"].max() - m["波动度"].min() + 1e-9)
    score["污染天数"] = 1 - (m["污染天数"] - m["污染天数"].min()) / (m["污染天数"].max() - m["污染天数"].min() + 1e-9)
    score["臭氧均值"] = 1 - (m["臭氧均值"] - m["臭氧均值"].min()) / (m["臭氧均值"].max() - m["臭氧均值"].min() + 1e-9)

    categories = score.columns.tolist()
    fig = go.Figure()
    for c in score.index:
        fig.add_trace(go.Scatterpolar(
            r=score.loc[c].tolist(),
            theta=categories,
            fill="toself",
            name=c
        ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
        title="城市综合能力雷达图（归一化得分，越大越好）",
        height=450,
        margin=dict(l=10, r=10, t=50, b=20)
    )
    return fig

def calendar_heatmap(df: pd.DataFrame, year: int, metric: str = "AQI指数") -> go.Figure:
    """
    GitHub风格近似：以“周序号 x 星期”做热力图
    """
    d = df[(df["年"] == year)].dropna(subset=[metric]).copy()
    if d.empty:
        return go.Figure()

    d = d.sort_values("日期")
    d["weekday"] = d["日期"].dt.weekday  # Mon=0
    # 以年内第几周为列
    d["week"] = d["日期"].dt.isocalendar().week.astype(int)

    pivot = d.pivot_table(index="weekday", columns="week", values=metric, aggfunc="mean")
    ylabels = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

    fig = px.imshow(
        pivot,
        aspect="auto",
        title=f"{year} 年 {metric} 日历热力图（周 × 星期）",
        labels=dict(x="Week", y="Weekday", color=metric),
    )
    fig.update_yaxes(tickmode="array", tickvals=list(range(7)), ticktext=ylabels)
    fig.update_layout(height=380, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def anomaly_table(df: pd.DataFrame, metric: str = "AQI指数", window: int = 14, k: float = 2.5) -> pd.DataFrame:
    """
    异常：高于 rolling_mean + k*rolling_std 的点
    """
    d = df.dropna(subset=["日期", metric]).sort_values("日期").copy()
    if d.empty:
        return pd.DataFrame()

    d["rm"] = d[metric].rolling(window, min_periods=max(3, window//3)).mean()
    d["rs"] = d[metric].rolling(window, min_periods=max(3, window//3)).std(ddof=1)
    d["thr"] = d["rm"] + k * d["rs"]
    out = d[d[metric] > d["thr"]].copy()
    out["超阈值幅度"] = out[metric] - out["thr"]
    out = out.sort_values("超阈值幅度", ascending=False)
    return out[["日期", "城市名称", metric, "质量等级", "当天AQI排名", "超阈值幅度"]].head(30)

def window_compare_figure(df: pd.DataFrame, center_date: pd.Timestamp, metric: str = "AQI指数", days: int = 7) -> go.Figure:
    d = df.dropna(subset=["日期", metric]).copy()
    start = center_date - pd.Timedelta(days=days)
    end = center_date + pd.Timedelta(days=days)
    w = d[(d["日期"] >= start) & (d["日期"] <= end)].sort_values("日期")

    fig = px.line(w, x="日期", y=metric, color="城市名称",
                  title=f"{metric} 异常前后窗口对比（±{days}天）")
    fig.add_vline(x=center_date, line_dash="dash")
    fig.update_layout(height=380, margin=dict(l=10, r=10, t=50, b=10))
    return fig
