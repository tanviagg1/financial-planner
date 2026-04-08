"""Run this once to create the Excel template with sample data."""
import pandas as pd
from pathlib import Path

Path("data").mkdir(exist_ok=True)

sample = pd.DataFrame([
    {"Account": "IRA",     "Ticker": "VTI",  "Shares": 50,  "Cost_Basis": 210.00},
    {"Account": "IRA",     "Ticker": "VXUS", "Shares": 30,  "Cost_Basis": 55.00},
    {"Account": "Taxable", "Ticker": "AAPL", "Shares": 10,  "Cost_Basis": 145.00},
    {"Account": "Taxable", "Ticker": "MSFT", "Shares": 5,   "Cost_Basis": 280.00},
    {"Account": "401k",    "Ticker": "SPY",  "Shares": 20,  "Cost_Basis": 380.00},
])

with pd.ExcelWriter("data/holdings.xlsx", engine="openpyxl") as writer:
    sample.to_excel(writer, sheet_name="Holdings", index=False)

print("Created data/holdings.xlsx with sample data.")
print("Open the file, replace the sample data with your actual holdings, then run: python main.py")
