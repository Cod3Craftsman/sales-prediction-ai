import pandas as pd
import os


def calculate_cagr(start_value, end_value, years):
    return ((end_value / start_value) ** (1 / years) - 1) * 100


def analyze_and_generate_report():

    report_lines = []
    report_lines.append("===== AI GENERATED SALES FORECAST REPORT =====\n")

    # ---------------- TOTAL COMPANY ----------------
    df_total = pd.read_csv("outputs/forecast_total_5_years.csv")

    historical_total = df_total[df_total["ds"] <= "2025-12-01"]
    future_total = df_total[df_total["ds"] > "2025-12-01"]

    start_total = historical_total.iloc[-1]["yhat"]
    end_total = future_total.iloc[-1]["yhat"]

    total_cagr = calculate_cagr(start_total, end_total, 5)

    report_lines.append("TOTAL COMPANY PERFORMANCE:")
    report_lines.append(f"Projected 5-Year CAGR: {round(total_cagr, 2)}%\n")

    # ---------------- PRODUCT ANALYSIS ----------------
    product_files = [f for f in os.listdir("outputs") if f.startswith("forecast_product_")]

    best_product = None
    best_product_growth = -999

    report_lines.append("PRODUCT-WISE PERFORMANCE:")

    for file in product_files:
        df = pd.read_csv(f"outputs/{file}")

        historical = df[df["ds"] <= "2025-12-01"]
        future = df[df["ds"] > "2025-12-01"]

        start = historical.iloc[-1]["yhat"]
        end = future.iloc[-1]["yhat"]

        growth = calculate_cagr(start, end, 5)

        product_name = file.replace("forecast_product_", "").replace(".csv", "").replace("_", " ")

        report_lines.append(f"{product_name} → CAGR: {round(growth, 2)}%")

        if growth > best_product_growth:
            best_product_growth = growth
            best_product = product_name

    report_lines.append(f"\nFastest Growing Product: {best_product} ({round(best_product_growth, 2)}%)\n")

    # ---------------- REGION ANALYSIS ----------------
    region_files = [f for f in os.listdir("outputs") if f.startswith("forecast_region_")]

    best_region = None
    best_region_growth = -999

    report_lines.append("REGION-WISE PERFORMANCE:")

    for file in region_files:
        df = pd.read_csv(f"outputs/{file}")

        historical = df[df["ds"] <= "2025-12-01"]
        future = df[df["ds"] > "2025-12-01"]

        start = historical.iloc[-1]["yhat"]
        end = future.iloc[-1]["yhat"]

        growth = calculate_cagr(start, end, 5)

        region_name = file.replace("forecast_region_", "").replace(".csv", "").replace("_", " ")

        report_lines.append(f"{region_name} → CAGR: {round(growth, 2)}%")

        if growth > best_region_growth:
            best_region_growth = growth
            best_region = region_name

    report_lines.append(f"\nFastest Growing Region: {best_region} ({round(best_region_growth, 2)}%)\n")

    # ---------------- STRATEGIC RECOMMENDATION ----------------
    report_lines.append("AI-DRIVEN STRATEGIC INSIGHTS:")
    report_lines.append(f"- Focus marketing investment on {best_product}.")
    report_lines.append(f"- Expand operations in {best_region}.")
    report_lines.append("- Align inventory planning with projected growth trends.")
    report_lines.append("- Prepare for long-term revenue scaling.\n")

    report_lines.append("===== END OF REPORT =====")

    # Save report
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/business_summary.txt", "w", encoding="utf-8") as f:
        for line in report_lines:
            f.write(line + "\n")

    print("✅ Business Executive Report Generated Successfully.")


if __name__ == "__main__":
    analyze_and_generate_report()