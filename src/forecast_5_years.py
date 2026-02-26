import pandas as pd
from prophet import Prophet
import os
import matplotlib.pyplot as plt


def forecast_total_revenue(df):
    print("Forecasting Total Revenue...")

    monthly = df.groupby("Date")["Revenue"].sum().reset_index()
    monthly.columns = ["ds", "y"]

    model = Prophet(yearly_seasonality=True)
    model.fit(monthly)

    future = model.make_future_dataframe(periods=60, freq="MS")
    forecast = model.predict(future)

    forecast.to_csv("outputs/forecast_total_5_years.csv", index=False)

    fig = model.plot(forecast)
    plt.title("Total Revenue Forecast (5 Years)")
    plt.savefig("outputs/plots/total_revenue_forecast.png")
    plt.close()


def forecast_product_wise(df):
    print("Forecasting Product-wise Revenue...")

    products = df["Product_Name"].unique()

    for product in products:
        product_df = df[df["Product_Name"] == product]
        monthly = product_df.groupby("Date")["Revenue"].sum().reset_index()
        monthly.columns = ["ds", "y"]

        model = Prophet(yearly_seasonality=True)
        model.fit(monthly)

        future = model.make_future_dataframe(periods=60, freq="MS")
        forecast = model.predict(future)

        safe_name = product.replace(" ", "_")
        forecast.to_csv(f"outputs/forecast_product_{safe_name}.csv", index=False)

        fig = model.plot(forecast)
        plt.title(f"{product} Revenue Forecast (5 Years)")
        plt.savefig(f"outputs/plots/product_{safe_name}.png")
        plt.close()


def forecast_region_wise(df):
    print("Forecasting Region-wise Revenue...")

    regions = df["Region"].unique()

    for region in regions:
        region_df = df[df["Region"] == region]
        monthly = region_df.groupby("Date")["Revenue"].sum().reset_index()
        monthly.columns = ["ds", "y"]

        model = Prophet(yearly_seasonality=True)
        model.fit(monthly)

        future = model.make_future_dataframe(periods=60, freq="MS")
        forecast = model.predict(future)

        safe_name = region.replace(" ", "_")
        forecast.to_csv(f"outputs/forecast_region_{safe_name}.csv", index=False)

        fig = model.plot(forecast)
        plt.title(f"{region} Revenue Forecast (5 Years)")
        plt.savefig(f"outputs/plots/region_{safe_name}.png")
        plt.close()


def main():
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("outputs/plots", exist_ok=True)

    df = pd.read_csv("data/processed/cleaned_sales.csv")
    df["Date"] = pd.to_datetime(df["Date"])

    forecast_total_revenue(df)
    forecast_product_wise(df)
    forecast_region_wise(df)

    print("✅ Multi-level 5-Year Forecast Completed Successfully.")


if __name__ == "__main__":
    main()