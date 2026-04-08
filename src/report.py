from tabulate import tabulate
from pathlib import Path
import datetime


def print_report(results: dict, advice: str, save: bool = True):
    holdings = results["holdings"]

    table_data = []
    for _, row in holdings.iterrows():
        table_data.append([
            row["Account"],
            row["Ticker"],
            f"{row['Shares']:.2f}",
            f"${row['Cost_Basis']:.2f}",
            f"${row['Current_Price']:.2f}",
            f"${row['Current_Value']:,.2f}",
            f"${row['Gain_Loss_Dollar']:,.2f}",
            f"{row['Gain_Loss_Pct']:.1f}%",
            f"{row['Allocation_Pct']:.1f}%",
        ])

    headers = ["Account", "Ticker", "Shares", "Cost Basis", "Price", "Value", "Gain/Loss $", "Gain/Loss %", "Alloc %"]

    output_lines = []
    output_lines.append("\n" + "=" * 80)
    output_lines.append("  PORTFOLIO ANALYSIS REPORT")
    output_lines.append(f"  Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
    output_lines.append("=" * 80)

    output_lines.append("\n--- HOLDINGS ---\n")
    output_lines.append(tabulate(table_data, headers=headers, tablefmt="rounded_outline"))

    output_lines.append("\n--- PORTFOLIO SUMMARY ---\n")
    output_lines.append(f"  Total Value:    ${results['total_value']:>12,.2f}")
    output_lines.append(f"  Total Invested: ${results['total_invested']:>12,.2f}")
    output_lines.append(f"  Total Gain:     ${results['total_gain_dollar']:>12,.2f}  ({results['total_return_pct']:.1f}%)")

    output_lines.append("\n--- ACCOUNT BREAKDOWN ---\n")
    for _, row in results["by_account"].iterrows():
        output_lines.append(f"  {row['Account']:<20} ${row['Value']:>12,.2f}  ({row['Allocation_Pct']:.1f}%)")

    output_lines.append("\n--- AI ADVISOR ADVICE ---\n")
    output_lines.append(advice)
    output_lines.append("\n" + "=" * 80 + "\n")

    report_text = "\n".join(output_lines)
    print(report_text)

    if save:
        Path("output").mkdir(exist_ok=True)
        filename = f"output/report_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.txt"
        Path(filename).write_text(report_text)
        print(f"Report saved to: {filename}")
