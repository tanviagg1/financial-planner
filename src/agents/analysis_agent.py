from .base import BaseAgent
from .context import AgentContext
from src.analysis import run_analysis


class AnalysisAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        if context.holdings_df is None:
            raise ValueError("No holdings data. Run DataLoaderAgent first.")
        if context.prices is None:
            raise ValueError("No prices data. Run PriceFetcherAgent first.")

        context.analysis_results = run_analysis(context.holdings_df, context.prices)

        total = context.analysis_results["total_value"]
        ret = context.analysis_results["total_return_pct"]
        print(f"  Portfolio value: ${total:,.2f}  |  Return: {ret:.1f}%")

        return context
