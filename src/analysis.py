import pandas as pd


def run_analysis(df: pd.DataFrame, prices: dict[str, float]) -> dict:
    df = df.copy()
    df["Current_Price"] = df["Ticker"].map(prices)
    df = df[df["Current_Price"].notna()].copy()

    df["Current_Value"] = df["Shares"] * df["Current_Price"]
    df["Cost_Basis_Total"] = df["Shares"] * df["Cost_Basis"]
    df["Gain_Loss_Dollar"] = df["Current_Value"] - df["Cost_Basis_Total"]
    df["Gain_Loss_Pct"] = (df["Gain_Loss_Dollar"] / df["Cost_Basis_Total"]) * 100

    total_value = df["Current_Value"].sum()
    total_invested = df["Cost_Basis_Total"].sum()
    total_gain = df["Gain_Loss_Dollar"].sum()
    total_return_pct = (total_gain / total_invested) * 100 if total_invested else 0

    df["Allocation_Pct"] = (df["Current_Value"] / total_value) * 100

    by_account = (
        df.groupby("Account")["Current_Value"]
        .sum()
        .reset_index()
        .rename(columns={"Current_Value": "Value"})
    )
    by_account["Allocation_Pct"] = (by_account["Value"] / total_value) * 100

    top_performers = df.nlargest(3, "Gain_Loss_Pct")[["Ticker", "Gain_Loss_Pct"]].to_dict("records")
    worst_performers = df.nsmallest(3, "Gain_Loss_Pct")[["Ticker", "Gain_Loss_Pct"]].to_dict("records")

    return {
        "holdings": df,
        "total_value": total_value,
        "total_invested": total_invested,
        "total_gain_dollar": total_gain,
        "total_return_pct": total_return_pct,
        "by_account": by_account,
        "top_performers": top_performers,
        "worst_performers": worst_performers,
    }
