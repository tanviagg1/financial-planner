# Import BaseAgent to inherit from
from .base import BaseAgent
# Import AgentContext to type the context parameter
from .context import AgentContext
# Import function that calls yfinance to fetch live stock prices
from src.prices import fetch_prices


# Agent 2: Fetches current stock prices from Yahoo Finance
# PREREQUISITE: DataLoaderAgent must have run first (needs context.tickers)
class PriceFetcherAgent(BaseAgent):
    # Implement the run() method required by BaseAgent
    def run(self, context: AgentContext) -> AgentContext:
        # Check if DataLoaderAgent populated the tickers list
        if not context.tickers:
            # If no tickers, error because DataLoaderAgent must run first
            raise ValueError("No tickers to fetch. Run DataLoaderAgent first.")

        # Print which tickers we'll fetch prices for
        print(f"  Fetching prices for: {', '.join(context.tickers)}")
        # Call fetch_prices() from src/prices.py to get live prices from yfinance
        # Returns dict like {'VTI': 333.70, 'AAPL': 258.90, 'SPY': 676.01, ...}
        prices = fetch_prices(context.tickers)

        # Store the prices dict in context
        context.prices = prices
        # Find any tickers where price is None (fetch failed), store in a list
        context.failed_tickers = [t for t, p in prices.items() if p is None]

        # If some price fetches failed, print a warning
        if context.failed_tickers:
            print(f"  Warning: Could not fetch prices for: {', '.join(context.failed_tickers)}")

        # Return context enriched with prices and failed_tickers
        return context
