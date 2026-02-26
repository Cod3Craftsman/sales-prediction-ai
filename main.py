from src.generate_data import generate_real_sales_data
from src.preprocess import preprocess_data
from src.forecast_5_years import main as forecast_main
from src.business_analysis import analyze_and_generate_report


def run_pipeline():

    print("\n===== SALES PREDICTION THROUGH AI PIPELINE STARTED =====\n")

    # Step 1: Generate Historical Data
    generate_real_sales_data()

    # Step 2: Preprocess Data
    preprocess_data()

    # Step 3: Forecast 5-Year Revenue
    forecast_main()

    # Step 4: Generate Business Intelligence Report
    analyze_and_generate_report()

    print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====")
    print("Check the 'outputs' folder for forecast results and report.\n")


if __name__ == "__main__":
    run_pipeline()