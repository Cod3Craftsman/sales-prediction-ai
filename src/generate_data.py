import pandas as pd
import numpy as np
import os

def generate_real_sales_data():

    np.random.seed(42)

    # Monthly data from 2020 to 2025
    dates = pd.date_range(start="2020-01-01", end="2025-12-01", freq="MS")

    products = {
        "Dell Inspiron 15": 55000,
        "HP Pavilion 14": 52000,
        "iPhone 14": 75000,
        "Samsung Galaxy S23": 68000,
        "iPad 10th Gen": 42000,
        "OnePlus 11R": 45000
    }

    regions = {
        "Kolkata": 1.0,
        "Delhi": 1.2,
        "Mumbai": 1.3,
        "Bangalore": 1.25,
        "Hyderabad": 1.15
    }

    data = []
    inflation = 1.00

    for date in dates:
        month = date.month

        # Seasonality
        if month in [10, 11, 12]:
            seasonal_factor = 1.4
        elif month in [6, 7]:
            seasonal_factor = 0.9
        else:
            seasonal_factor = 1.0

        inflation += 0.002  # gradual yearly inflation
        competitor_index = np.random.uniform(0.8, 1.2)

        for product, base_price in products.items():
            for region, region_multiplier in regions.items():

                marketing_spend = np.random.randint(200000, 600000)
                discount = np.random.choice([5, 10, 15, 20])

                adjusted_price = base_price * inflation

                base_units = 80 * region_multiplier * seasonal_factor
                marketing_effect = marketing_spend / 100000
                noise = np.random.randint(-10, 15)

                units_sold = int((base_units + marketing_effect + noise) * competitor_index)

                revenue = units_sold * adjusted_price * (1 - discount / 100)

                data.append([
                    date,
                    product,
                    region,
                    round(adjusted_price, 2),
                    discount,
                    marketing_spend,
                    units_sold,
                    round(revenue, 2)
                ])

    df = pd.DataFrame(data, columns=[
        "Date",
        "Product_Name",
        "Region",
        "Price",
        "Discount",
        "Marketing_Spend",
        "Units_Sold",
        "Revenue"
    ])

    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/retail_sales_2020_2025.csv", index=False)

    print("✅ Historical dataset created successfully.")


if __name__ == "__main__":
    generate_real_sales_data()