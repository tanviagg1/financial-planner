from pathlib import Path
from .base import BaseAgent
from .context import AgentContext
from src.csv_loader import load_all_csvs
from src.loader import load_holdings


class DataLoaderAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        data_dir = Path(context.data_dir)
        csv_files = list(data_dir.glob("*.csv"))
        excel_file = data_dir / "holdings.xlsx"

        if csv_files:
            print(f"  Found {len(csv_files)} CSV file(s) — using CSV import.")
            df = load_all_csvs(context.data_dir)
        elif excel_file.exists():
            print("  Loading holdings from holdings.xlsx...")
            df = load_holdings(str(excel_file))
        else:
            raise FileNotFoundError(
                "No data found. Add CSV exports or holdings.xlsx to the data/ folder."
            )

        context.holdings_df = df
        context.account_count = df["Account"].nunique()
        context.tickers = df["Ticker"].unique().tolist()

        print(f"  Loaded {len(df)} holdings across {context.account_count} account(s).")
        return context
