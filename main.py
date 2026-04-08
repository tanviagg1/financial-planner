import sys
from src.loader import load_holdings
from src.prices import fetch_prices
from src.analysis import run_analysis
from src.advisor import get_advice
from src.report import print_report


def main():
    print("Loading holdings from data/holdings.xlsx...")
    df = load_holdings("data/holdings.xlsx")
    print(f"Loaded {len(df)} holdings across {df['Account'].nunique()} account(s).")

    tickers = df["Ticker"].unique().tolist()
    print(f"Fetching live prices for: {', '.join(tickers)}...")
    prices = fetch_prices(tickers)

    print("Running analysis...")
    results = run_analysis(df, prices)

    print("Getting AI advice from Claude...")
    advice = get_advice(results)

    print_report(results, advice, save=True)


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please create data/holdings.xlsx using the provided template.")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
