# Import ollama library to call local Ollama/llama3 model
import ollama
# Import BaseAgent to inherit from
from .base import BaseAgent
# Import AgentContext to type the context parameter
from .context import AgentContext

# Set which Ollama model to use for AI tasks
MODEL = "llama3"


# Agent 4: Uses AI (Ollama/llama3) to create a narrative summary of the portfolio
# PREREQUISITE: AnalysisAgent must have run first (needs context.analysis_results)
# This agent converts raw numbers into human-readable prose
class AnalysisSummaryAgent(BaseAgent):
    # Implement the run() method required by BaseAgent
    def run(self, context: AgentContext) -> AgentContext:
        # Check if AnalysisAgent populated the analysis_results
        if context.analysis_results is None:
            # If no analysis results, error because AnalysisAgent must run first
            raise ValueError("No analysis results. Run AnalysisAgent first.")

        # For brevity, alias the analysis_results dict as 'r'
        r = context.analysis_results

        # Format top 3 performers as a string (e.g., "VTI (58.9%), AAPL (78.6%)")
        top = ", ".join(
            f"{p['Ticker']} ({p['Gain_Loss_Pct']:.1f}%)" for p in r["top_performers"]
        )
        # Format worst 3 performers as a string (e.g., "MSFT (33.7%)")
        worst = ", ".join(
            f"{p['Ticker']} ({p['Gain_Loss_Pct']:.1f}%)" for p in r["worst_performers"]
        )
        # Create multi-line text of account breakdown (e.g., "  - 401k: 36.4% of portfolio")
        account_lines = "\n".join(
            f"  - {row['Account']}: {row['Allocation_Pct']:.1f}% of portfolio"
            for _, row in r["by_account"].iterrows()
        )
        # Create multi-line text of all holdings (e.g., "  - VTI: 45.0% allocation, 58.9% return")
        holdings_lines = "\n".join(
            f"  - {row['Ticker']}: {row['Allocation_Pct']:.1f}% allocation, {row['Gain_Loss_Pct']:.1f}% return"
            for _, row in r["holdings"].iterrows()
        )

        # Assemble the raw portfolio data into a formatted text block for the AI
        # This is what we'll send to Ollama to convert into narrative prose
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

        # Call the Ollama API to get AI-generated narrative summary
        # This is a local LLM call (not cloud-based), using llama3 model
        response = ollama.chat(
            # Use the llama3 model
            model=MODEL,
            # Send a single user message with the portfolio data
            messages=[{
                # "user" role means this is the user asking a question
                "role": "user",
                # The prompt: give Ollama the task and data
                "content": (
                    "You are a financial data analyst. Given the following raw portfolio metrics, "
                    "produce a clear, concise, structured narrative summary. Include: overall performance, "
                    "account breakdown, top/worst performers, and any notable concentration or diversification observations.\n\n"
                    f"{raw_data}"
                ),
            }],
        )

        # Extract the text response from Ollama's response object
        # response["message"]["content"] is the AI-generated narrative text
        context.portfolio_summary = response["message"]["content"]
        # Print that the summary was generated
        print("  Portfolio summary generated.")
        # Return context enriched with the portfolio_summary
        return context
