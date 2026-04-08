import ollama
from .base import BaseAgent
from .context import AgentContext

MODEL = "llama3"


class AdvisorAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        if context.portfolio_summary is None:
            raise ValueError("No portfolio summary. Run AnalysisSummaryAgent first.")

        response = ollama.chat(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": (
                    "You are a personal finance advisor. Below is a structured summary of an investment portfolio. "
                    "Provide actionable advice covering: "
                    "1) Diversification assessment, "
                    "2) Risk observations, "
                    "3) Specific suggestions for improvement, "
                    "4) Any notable concerns.\n\n"
                    f"{context.portfolio_summary}"
                ),
            }],
        )

        context.advice = response["message"]["content"]
        print("  Financial advice generated.")
        return context
