from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional
import pandas as pd


@dataclass
class AgentContext:
    # --- Input Configuration ---
    data_dir: str = "data"
    output_dir: str = "output"
    save_report: bool = True

    # --- Stage 1: Data Loading ---
    holdings_df: Optional[pd.DataFrame] = None
    account_count: int = 0
    tickers: list[str] = field(default_factory=list)

    # --- Stage 2: Price Fetching ---
    prices: Optional[dict[str, Optional[float]]] = None
    failed_tickers: list[str] = field(default_factory=list)

    # --- Stage 3: Quantitative Analysis ---
    analysis_results: Optional[dict] = None

    # --- Stage 4: AI Portfolio Summary ---
    portfolio_summary: Optional[str] = None

    # --- Stage 5: AI Financial Advice ---
    advice: Optional[str] = None

    # --- Stage 6: Reporting ---
    report_path: Optional[str] = None

    # --- Pipeline Metadata ---
    timings: dict[str, float] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
