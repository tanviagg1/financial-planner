# Import sys for clean error exit handling
import sys

# Import all the agent classes and context from the agents module
from src.agents import (
    AgentContext,              # Data container that flows through the pipeline
    SequentialPipeline,        # Pipeline runner that executes agents in order
    DataLoaderAgent,           # Agent 1: Loads holdings from CSV or Excel
    PriceFetcherAgent,         # Agent 2: Fetches live stock prices from yfinance
    AnalysisAgent,             # Agent 3: Calculates gain/loss, allocation %, etc
    AnalysisSummaryAgent,      # Agent 4: Uses Ollama to create a portfolio narrative
    AdvisorAgent,              # Agent 5: Uses Ollama to generate financial advice
    ReportAgent,               # Agent 6: Prints and saves the final report
)


# Main entry point function - orchestrates the entire pipeline
def main():
    # Step 1: Create an initial context with configuration
    # This context will flow through all 6 agents, each one enriching it with data
    context = AgentContext(
        data_dir="data",           # Where to look for holdings.xlsx or CSV files
        output_dir="output",       # Where to save reports
        save_report=True           # Whether to save the report to a file
    )

    # Step 2: Create a pipeline with 6 agents in sequence
    # Each agent will run one after another, passing context forward
    pipeline = SequentialPipeline(agents=[
        DataLoaderAgent(),         # Load holdings data
        PriceFetcherAgent(),       # Fetch latest stock prices
        AnalysisAgent(),           # Run quantitative analysis
        AnalysisSummaryAgent(),    # Generate AI summary of portfolio
        AdvisorAgent(),            # Generate AI financial advice
        ReportAgent(),             # Print and save final report
    ])

    # Step 3: Run the entire pipeline
    # The context flows: DataLoaderAgent → PriceFetcherAgent → AnalysisAgent →
    # AnalysisSummaryAgent → AdvisorAgent → ReportAgent
    pipeline.run(context)


# Check if this script is being run directly (not imported)
if __name__ == "__main__":
    # Wrap main() in try/except to handle and display errors gracefully
    try:
        main()
    # Catch specific file-not-found errors (e.g., missing holdings.xlsx)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    # Catch all other errors
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
