import pandas as pd
from pathlib import Path


# Column mappings per brokerage: (ticker, shares, cost_basis_per_share)
BROKERAGE_SCHEMAS = {
    "fidelity": {
        "ticker": "Symbol",
        "shares": "Quantity",
        "cost_basis_total": "Cost Basis Total",   # divide by shares to get per-share
        "cost_basis_per_share": "Average Cost Basis",
        "detect_column": "Average Cost Basis",
    },
    "schwab": {
        "ticker": "Symbol",
        "shares": "Quantity",
        "cost_basis_total": "Cost Basis",         # divide by shares to get per-share
        "cost_basis_per_share": None,
        "detect_column": "Security Type",
    },
    "robinhood": {
        "ticker": "Symbol",
        "shares": "Quantity",
        "cost_basis_total": None,
        "cost_basis_per_share": "Average Cost",
        "detect_column": "Average Cost",
    },
}


def detect_brokerage(columns: list[str]) -> str | None:
    col_set = set(columns)
    for name, schema in BROKERAGE_SCHEMAS.items():
        if schema["detect_column"] in col_set:
            return name
    return None


def parse_number(value) -> float | None:
    if pd.isna(value):
        return None
    cleaned = str(value).replace("$", "").replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def load_csv(file_path: str, account_name: str | None = None) -> pd.DataFrame:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path.resolve()}")

    # Skip brokerage header lines (Fidelity/Schwab add metadata rows at top)
    raw = pd.read_csv(path, skiprows=_detect_header_rows(path), thousands=",")

    # Strip whitespace from column names
    raw.columns = [c.strip() for c in raw.columns]

    brokerage = detect_brokerage(raw.columns.tolist())
    if not brokerage:
        raise ValueError(
            f"Could not detect brokerage format in {path.name}.\n"
            "Supported: Fidelity, Schwab, Robinhood.\n"
            "Columns found: " + ", ".join(raw.columns.tolist())
        )

    print(f"Detected format: {brokerage.title()}")
    schema = BROKERAGE_SCHEMAS[brokerage]

    df = pd.DataFrame()
    df["Ticker"] = raw[schema["ticker"]].astype(str).str.upper().str.strip()
    df["Shares"] = raw[schema["shares"]].apply(parse_number)

    if schema["cost_basis_per_share"] and schema["cost_basis_per_share"] in raw.columns:
        df["Cost_Basis"] = raw[schema["cost_basis_per_share"]].apply(parse_number)
    elif schema["cost_basis_total"] and schema["cost_basis_total"] in raw.columns:
        cost_total = raw[schema["cost_basis_total"]].apply(parse_number)
        df["Cost_Basis"] = cost_total / df["Shares"]
    else:
        raise ValueError(f"Cannot determine cost basis from {brokerage.title()} CSV.")

    df["Account"] = account_name or path.stem

    # Drop rows with missing data or non-ticker rows (e.g. cash, totals)
    df = df.dropna(subset=["Ticker", "Shares", "Cost_Basis"])
    df = df[~df["Ticker"].str.contains(r"(Cash|Pending|Total|--|n/a)", case=False, na=True)]
    df = df[df["Shares"] > 0]

    return df[["Account", "Ticker", "Shares", "Cost_Basis"]].reset_index(drop=True)


def _detect_header_rows(path: Path) -> int:
    """Fidelity and Schwab add metadata rows before the actual header."""
    with open(path, "r", encoding="utf-8-sig") as f:
        for i, line in enumerate(f):
            if "Symbol" in line:
                return i
    return 0


def load_all_csvs(data_dir: str = "data") -> pd.DataFrame:
    """Load all CSV files from the data directory and combine them."""
    csv_files = list(Path(data_dir).glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {data_dir}/")

    frames = []
    for f in csv_files:
        print(f"Loading {f.name}...")
        account_name = f.stem.replace("_", " ").replace("-", " ").title()
        df = load_csv(str(f), account_name=account_name)
        frames.append(df)
        print(f"  → {len(df)} holdings loaded")

    return pd.concat(frames, ignore_index=True)
