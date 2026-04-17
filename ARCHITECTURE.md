# Finance Analyzer - Sequential Agent Architecture

## Entry Point: `main.py`

When you run `python main.py`:

1. **Create initial context**: `AgentContext(data_dir="data", output_dir="output", save_report=True)`
   - This is the state object that flows through the pipeline
   - Starts with just configuration, gets enriched with data at each step

2. **Create pipeline**: `SequentialPipeline(agents=[...])`
   - List of 6 agents in execution order

3. **Run pipeline**: `pipeline.run(context)`
   - Each agent runs in sequence
   - Each agent receives context, does one job, returns enriched context

---

## The 6 Agents (Sequential Flow)

```
START
  ↓
[1] DataLoaderAgent
    Reads: data_dir (from config)
    Writes: holdings_df, tickers, account_count
    Status: ✓ No AI
  ↓
[2] PriceFetcherAgent
    Reads: tickers (from previous agent)
    Writes: prices, failed_tickers
    Status: ✓ No AI, calls yfinance
  ↓
[3] AnalysisAgent
    Reads: holdings_df, prices (from previous agents)
    Writes: analysis_results
    Status: ✓ No AI, pure calculations
  ↓
[4] AnalysisSummaryAgent
    Reads: analysis_results (from previous agent)
    Writes: portfolio_summary
    Status: 🤖 Uses AI (Ollama/llama3), converts numbers → narrative prose
  ↓
[5] AdvisorAgent
    Reads: portfolio_summary (from previous agent)
    Writes: advice
    Status: 🤖 Uses AI (Ollama/llama3), generates financial advice
  ↓
[6] ReportAgent
    Reads: analysis_results, advice (from previous agents)
    Writes: report_path
    Status: ✓ No AI, prints & saves final report
  ↓
END
```

---

## AgentContext: The Shared State

All fields in `AgentContext` start as `None` or empty. Agents populate fields in stages:

### Input Configuration
- `data_dir` = "data" → where to find CSV or Excel files
- `output_dir` = "output" → where to save reports
- `save_report` = True → whether to save to a file

### After DataLoaderAgent
- `holdings_df` = DataFrame with columns [Account, Ticker, Shares, Cost_Basis]
- `tickers` = ['VTI', 'AAPL', 'SPY', ...]
- `account_count` = 3

### After PriceFetcherAgent
- `prices` = {'VTI': 333.70, 'AAPL': 258.90, 'SPY': 676.01, ...}
- `failed_tickers` = [] (or list of ones that failed)

### After AnalysisAgent
- `analysis_results` = dict with:
  - `holdings` (DataFrame with gain/loss calculations)
  - `total_value`
  - `total_return_pct`
  - `by_account` (breakdown by 401k, IRA, Taxable)
  - `top_performers` & `worst_performers`

### After AnalysisSummaryAgent
- `portfolio_summary` = AI-generated narrative (e.g., "Your portfolio has $37k in value...")

### After AdvisorAgent
- `advice` = AI-generated financial advice (e.g., "Consider rebalancing...")

### After ReportAgent
- `report_path` = "output/report_20260408_1654.txt"

### Pipeline Metadata (filled throughout)
- `timings` = {'DataLoaderAgent': 0.06, 'PriceFetcherAgent': 1.26, ...}
- `errors` = [] (list of errors if any occurred)

---

## How to Modify an Agent

Each agent is a class that inherits from `BaseAgent`:

```python
class MyAgent(BaseAgent):
    def run(self, context: AgentContext) -> AgentContext:
        # Validate prerequisites
        if context.some_field is None:
            raise ValueError("Upstream agent did not run")

        # Do work (read from context, call external API, etc.)
        result = do_work(context.some_field)

        # Enrich context
        context.new_field = result

        # Return enriched context
        return context
```

**Key rules:**
1. Read from context (don't assume global state)
2. Validate all prerequisites at the start
3. Modify context fields with results
4. Return context (not the result alone)
5. Print progress so pipeline logging shows something happened

---

## Adding a New Agent

1. Create `src/agents/my_agent.py`
2. Inherit from `BaseAgent`
3. Implement `run(context) -> context`
4. Add to the agents list in `main.py`
5. The pipeline will automatically:
   - Call your agent in sequence
   - Pass context forward
   - Track timing
   - Print your agent's name

---

## Understanding the Code with Comments

I've added detailed comments to these key files:
- `main.py` — Entry point & pipeline assembly
- `src/agents/context.py` — Shared state definition
- `src/agents/base.py` — Abstract agent interface
- `src/agents/pipeline.py` — Pipeline executor
- `src/agents/data_loader_agent.py` — Example agent (non-AI)
- `src/agents/analysis_summary_agent.py` — Example agent (with AI)

Read these files in order to understand how data flows through the system.

---

## Run the Pipeline

```bash
python main.py
```

Output will show:
```
Starting pipeline (6 agents)
----------------------------------------
[DataLoaderAgent]
  Loaded 5 holdings across 3 account(s).
  Done in 0.06s

[PriceFetcherAgent]
  Fetching prices for: VTI, AAPL, MSFT, SPY, VXUS
  Done in 1.26s

[AnalysisAgent]
  Portfolio value: $37,102.75  |  Return: 64.2%
  Done in 0.01s

[AnalysisSummaryAgent]
  Portfolio summary generated.
  Done in 25.91s

[AdvisorAgent]
  Financial advice generated.
  Done in 19.62s

[ReportAgent]
  [Full report table and text printed here]
  Report saved to: output/report_20260408_1654.txt
  Done in 0.02s

----------------------------------------
Pipeline complete.
  Timings: DataLoaderAgent (0.06s) → PriceFetcherAgent (1.26s) → AnalysisAgent (0.01s) → AnalysisSummaryAgent (25.91s) → AdvisorAgent (19.62s) → ReportAgent (0.02s)
```

Each timing shows how long that agent took. The AI agents (AnalysisSummaryAgent, AdvisorAgent) take the longest because they call Ollama/llama3 which needs to generate text.
