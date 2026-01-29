from __future__ import annotations
import pandas as pd

def kpi_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {}

    d = df.dropna(subset=["AQI指数"]).copy()
    if d.empty:
        return {}

    avg_aqi = float(d["AQI指数"].mean())
    std_aqi = float(d["AQI指数"].std(ddof=1)) if len(d) > 1 else 0.0
    iqr = float(d["AQI指数"].quantile(0.75) - d["AQI指数"].quantile(0.25))

    worst_row = d.loc[d["AQI指数"].idxmax()]
    worst_day = worst_row["日期"].date()
    worst_val = float(worst_row["AQI指数"])

    # 优良天数占比
    good = d[d["质量等级"].isin(["优", "良"])]
    good_ratio = float(len(good) / len(d)) if len(d) else 0.0

    # 近 14 天风险提示（阈值 150）
    last14 = d.sort_values("日期").tail(14)
    risk_cnt = int((last14["AQI指数"] > 150).sum()) if not last14.empty else 0

    return {
        "avg_aqi": avg_aqi,
        "good_ratio": good_ratio,
        "worst_day": worst_day,
        "worst_val": worst_val,
        "std_aqi": std_aqi,
        "iqr_aqi": iqr,
        "risk_cnt_14d": risk_cnt,
    }

def period_compare(df: pd.DataFrame) -> float | None:
    """
    用 当前范围 vs 同长度上一周期 计算 AQI 均值变化率（环比感）
    """
    d = df.dropna(subset=["AQI指数"]).sort_values("日期")
    if d.empty:
        return None

    start, end = d["日期"].min(), d["日期"].max()
    days = (end - start).days + 1
    prev_end = start - pd.Timedelta(days=1)
    prev_start = prev_end - pd.Timedelta(days=days - 1)

    cur_mean = d[(d["日期"] >= start) & (d["日期"] <= end)]["AQI指数"].mean()
    prev_mean = d[(d["日期"] >= prev_start) & (d["日期"] <= prev_end)]["AQI指数"].mean()

    if pd.isna(prev_mean) or prev_mean == 0:
        return None
    return float((cur_mean - prev_mean) / prev_mean)

def insights(df: pd.DataFrame) -> list[str]:
    """
    生成 3-5 条 产品式洞察
    """
    if df.empty:
        return ["暂无数据，调整筛选条件后再试。"]

    d = df.dropna(subset=["AQI指数"]).copy()
    if d.empty:
        return ["AQI 缺失较多，建议检查数据质量。"]

    out = []

    # 季节性：按月均值最高的月份
    by_m = d.groupby("月")["AQI指数"].mean().sort_values(ascending=False)
    if not by_m.empty:
        out.append(f"污染更重的月份倾向出现在 **{int(by_m.index[0])} 月**（该月 AQI 均值最高）。")

    # O3 夏季倾向（示例：6-8月 vs 12-2月）
    if "臭氧" in d.columns and d["臭氧"].notna().any():
        summer = d[d["月"].isin([6, 7, 8])]["臭氧"].mean()
        winter = d[d["月"].isin([12, 1, 2])]["臭氧"].mean()
        if pd.notna(summer) and pd.notna(winter) and winter != 0:
            delta = (summer - winter) / abs(winter)
            out.append(f"臭氧在夏季（6月 - 8月）均值相对冬季（12月 - 2月）变化约 **{delta:.0%}**。")

    # 波动性提示
    vol = d["AQI指数"].std(ddof=1) if len(d) > 1 else 0
    out.append(f"AQI 波动度（标准差）约为 **{vol:.1f}**，数值越大说明空气质量更不稳定。")

    # 最差日
    worst = d.loc[d["AQI指数"].idxmax()]
    out.append(f"最差一天为 **{worst['日期'].date()}**，AQI = **{float(worst['AQI指数']):.0f}**。")

    return out[:5]
