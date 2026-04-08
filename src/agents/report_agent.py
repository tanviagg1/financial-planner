from .base import BaseAgent
from .context import AgentContext
from src.report import print_report


class ReportAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        if context.analysis_results is None:
            raise ValueError("No analysis results. Run AnalysisAgent first.")
        if context.advice is None:
            raise ValueError("No advice. Run AdvisorAgent first.")

        print_report(context.analysis_results, context.advice, save=context.save_report)
        return context
