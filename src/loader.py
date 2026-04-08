import pandas as pd
from pathlib import Path

REQUIRED_COLUMNS = {"Account", "Ticker", "Shares", "Cost_Basis"}


def load_holdings(file_path: str = "data/holdings.xlsx") -> pd.DataFrame:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Holdings file not found: {path.resolve()}")

    df = pd.read_excel(path, sheet_name="Holdings")

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns in Holdings sheet: {missing}")

    df["Ticker"] = df["Ticker"].str.upper().str.strip()
    df["Account"] = df["Account"].str.strip()
    df["Shares"] = pd.to_numeric(df["Shares"], errors="raise")
    df["Cost_Basis"] = pd.to_numeric(df["Cost_Basis"], errors="raise")

    df = df.dropna(subset=["Ticker", "Shares", "Cost_Basis"])
    return df.reset_index(drop=True)
