import sys
from pathlib import Path
from src.loader import load_holdings
from src.csv_loader import load_all_csvs
from src.prices import fetch_prices
from src.analysis import run_analysis
from src.advisor import get_advice
from src.report import print_report


def load_data() -> object:
    data_dir = Path("data")
    csv_files = list(data_dir.glob("*.csv"))
    excel_file = data_dir / "holdings.xlsx"

    if csv_files:
        print(f"Found {len(csv_files)} CSV file(s) in data/ — using CSV import.")
        return load_all_csvs("data")
    elif excel_file.exists():
        print("Loading holdings from data/holdings.xlsx...")
        return load_holdings(str(excel_file))
    else:
        raise FileNotFoundError(
            "No data found. Add CSV exports from your brokerage or holdings.xlsx to the data/ folder."
        )


def main():
    df = load_data()
    print(f"Loaded {len(df)} holdings across {df['Account'].nunique()} account(s).")

    tickers = df["Ticker"].unique().tolist()
    print(f"Fetching live prices for: {', '.join(tickers)}...")
    prices = fetch_prices(tickers)

    print("Running analysis...")
    results = run_analysis(df, prices)

    print("Getting AI advice...")
    advice = get_advice(results)

    print_report(results, advice, save=True)


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
