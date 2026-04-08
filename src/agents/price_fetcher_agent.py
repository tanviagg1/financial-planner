from .base import BaseAgent
from .context import AgentContext
from src.prices import fetch_prices


class PriceFetcherAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        if not context.tickers:
            raise ValueError("No tickers to fetch. Run DataLoaderAgent first.")

        print(f"  Fetching prices for: {', '.join(context.tickers)}")
        prices = fetch_prices(context.tickers)

        context.prices = prices
        context.failed_tickers = [t for t, p in prices.items() if p is None]

        if context.failed_tickers:
            print(f"  Warning: Could not fetch prices for: {', '.join(context.failed_tickers)}")

        return context
