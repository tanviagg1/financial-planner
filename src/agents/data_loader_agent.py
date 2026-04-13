# Import Path for file system operations
from pathlib import Path
# Import BaseAgent to inherit from
from .base import BaseAgent
# Import AgentContext to type the context parameter
from .context import AgentContext
# Import function to load multiple CSV files
from src.csv_loader import load_all_csvs
# Import function to load Excel file
from src.loader import load_holdings


# Agent 1: Loads the holdings data from either CSV files or an Excel file
# This is the first agent in the pipeline - it populates context.holdings_df
class DataLoaderAgent(BaseAgent):
    # Implement the run() method required by BaseAgent
    def run(self, context: AgentContext) -> AgentContext:
        # Create a Path object for the data directory (e.g., Path("data"))
        data_dir = Path(context.data_dir)
        # Search for all .csv files in the data directory
        csv_files = list(data_dir.glob("*.csv"))
        # Create a Path object for the expected Excel file
        excel_file = data_dir / "holdings.xlsx"

        # Check if any CSV files exist
        if csv_files:
            # Print how many CSV files we found
            print(f"  Found {len(csv_files)} CSV file(s) — using CSV import.")
            # Load all CSV files and combine them into one DataFrame
            df = load_all_csvs(context.data_dir)
        # If no CSV files, check if Excel file exists
        elif excel_file.exists():
            # Print that we're loading the Excel file
            print("  Loading holdings from holdings.xlsx...")
            # Load the Excel file into a DataFrame
            df = load_holdings(str(excel_file))
        # If neither CSV nor Excel file exists
        else:
            # Raise an error - we can't proceed without data
            raise FileNotFoundError(
                "No data found. Add CSV exports or holdings.xlsx to the data/ folder."
            )

        # Store the loaded DataFrame in the context
        context.holdings_df = df
        # Count how many unique account names exist (e.g., '401k', 'IRA', 'Taxable')
        context.account_count = df["Account"].nunique()
        # Extract list of unique stock symbols (e.g., ['VTI', 'AAPL', 'SPY'])
        context.tickers = df["Ticker"].unique().tolist()

        # Print summary of what was loaded
        print(f"  Loaded {len(df)} holdings across {context.account_count} account(s).")
        # Return the enriched context (now has holdings_df, account_count, tickers)
        return context
