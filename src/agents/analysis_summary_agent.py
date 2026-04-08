import ollama
from .base import BaseAgent
from .context import AgentContext

MODEL = "llama3"


class AnalysisSummaryAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        if context.analysis_results is None:
            raise ValueError("No analysis results. Run AnalysisAgent first.")

        r = context.analysis_results

        top = ", ".join(
            f"{p['Ticker']} ({p['Gain_Loss_Pct']:.1f}%)" for p in r["top_performers"]
        )
        worst = ", ".join(
            f"{p['Ticker']} ({p['Gain_Loss_Pct']:.1f}%)" for p in r["worst_performers"]
        )
        account_lines = "\n".join(
            f"  - {row['Account']}: {row['Allocation_Pct']:.1f}% of portfolio"
            for _, row in r["by_account"].iterrows()
        )
        holdings_lines = "\n".join(
            f"  - {row['Ticker']}: {row['Allocation_Pct']:.1f}% allocation, {row['Gain_Loss_Pct']:.1f}% return"
            for _, row in r["holdings"].iterrows()
        )

        raw_data = f"""Portfolio Metrics:
- Total Value: ${r['total_value']:,.2f}
- Total Invested: ${r['total_invested']:,.2f}
- Total Gain/Loss: ${r['total_gain_dollar']:,.2f} ({r['total_return_pct']:.1f}%)

Account Breakdown:
{account_lines}

Holdings:
{holdings_lines}

Top Performers: {top}
Worst Performers: {worst}
"""

        response = ollama.chat(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": (
                    "You are a financial data analyst. Given the following raw portfolio metrics, "
                    "produce a clear, concise, structured narrative summary. Include: overall performance, "
                    "account breakdown, top/worst performers, and any notable concentration or diversification observations.\n\n"
                    f"{raw_data}"
                ),
            }],
        )

        context.portfolio_summary = response["message"]["content"]
        print("  Portfolio summary generated.")
        return context
