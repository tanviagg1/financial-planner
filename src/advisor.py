import ollama

MODEL = "llama3"


def build_summary(results: dict) -> str:
    top = ", ".join(
        f"{p['Ticker']} ({p['Gain_Loss_Pct']:.1f}%)" for p in results["top_performers"]
    )
    worst = ", ".join(
        f"{p['Ticker']} ({p['Gain_Loss_Pct']:.1f}%)" for p in results["worst_performers"]
    )

    account_lines = "\n".join(
        f"  - {row['Account']}: {row['Allocation_Pct']:.1f}% of portfolio"
        for _, row in results["by_account"].iterrows()
    )

    holdings_lines = "\n".join(
        f"  - {row['Ticker']}: {row['Allocation_Pct']:.1f}% allocation, "
        f"{row['Gain_Loss_Pct']:.1f}% return"
        for _, row in results["holdings"].iterrows()
    )

    summary = f"""Portfolio Analysis Summary:

Overall Performance:
  - Total Portfolio Value: ${results['total_value']:,.2f}
  - Total Amount Invested: ${results['total_invested']:,.2f}
  - Total Gain/Loss: ${results['total_gain_dollar']:,.2f} ({results['total_return_pct']:.1f}%)

Account Breakdown:
{account_lines}

Holdings Breakdown:
{holdings_lines}

Top Performers: {top}
Worst Performers: {worst}
"""
    return summary


def get_advice(results: dict) -> str:
    summary = build_summary(results)

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": (
                    "You are a personal finance advisor. Below is a summary of an investment portfolio. "
                    "Please analyze it and provide actionable advice covering: "
                    "1) Diversification assessment, "
                    "2) Risk observations, "
                    "3) Specific suggestions for improvement, "
                    "4) Any notable concerns.\n\n"
                    f"{summary}"
                ),
            }
        ],
    )

    return response["message"]["content"]
