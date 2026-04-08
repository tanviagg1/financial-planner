import sys
from src.agents import (
    AgentContext,
    SequentialPipeline,
    DataLoaderAgent,
    PriceFetcherAgent,
    AnalysisAgent,
    AnalysisSummaryAgent,
    AdvisorAgent,
    ReportAgent,
)


def main():
    context = AgentContext(data_dir="data", output_dir="output", save_report=True)

    pipeline = SequentialPipeline(agents=[
        DataLoaderAgent(),
        PriceFetcherAgent(),
        AnalysisAgent(),
        AnalysisSummaryAgent(),
        AdvisorAgent(),
        ReportAgent(),
    ])

    pipeline.run(context)


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
