"""
Synthetic Diabetes Dataset Generator
Generates realistic blood glucose monitoring data for dashboard testing.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_diabetes_dataset(n_days=90, seed=42):
    """
    Generate a synthetic diabetes monitoring dataset.
    
    Columns:
    - datetime: timestamp of reading
    - glucose_mgdl: blood glucose level in mg/dL
    - carbs_g: carbohydrate intake (grams) at meal times
    - insulin_units: insulin dosage administered
    - activity: physical activity status
    """
    np.random.seed(seed)
    random.seed(seed)

    records = []
    start_date = datetime(2024, 1, 1, 6, 0, 0)

    # Readings per day: every ~2 hours = ~10 readings/day
    readings_per_day = 10
    total_readings = n_days * readings_per_day

    # Activity options
    activities = ["None", "None", "None", "Walking", "Walking", "Exercise", "Rest", "Sleep"]

    current_glucose = 110.0  # starting glucose

    for i in range(total_readings):
        day = i // readings_per_day
        reading_in_day = i % readings_per_day
        hour = 6 + reading_in_day * 2  # 6am to midnight
        if hour >= 24:
            hour = hour - 24

        timestamp = start_date + timedelta(days=day, hours=(reading_in_day * 2))

        # Simulate daily patterns
        # Post-meal spikes at breakfast (8am), lunch (12pm), dinner (6pm)
        meal_hours = [8, 12, 18]
        is_meal_time = hour in meal_hours

        # Carbs and insulin at meal times
        if is_meal_time:
            carbs = round(np.random.normal(55, 15), 1)
            carbs = max(10, carbs)
            insulin = round(carbs / 15 + np.random.normal(0, 0.5), 1)
            insulin = max(0, insulin)
            # Spike glucose after meal
            glucose_change = np.random.normal(40, 15)
        else:
            carbs = 0.0
            insulin = 0.0
            # Natural glucose drift
            glucose_change = np.random.normal(-5, 8)

        # Activity effect — lowers glucose
        activity = random.choice(activities)
        if activity == "Exercise":
            glucose_change -= np.random.normal(20, 5)
        elif activity == "Walking":
            glucose_change -= np.random.normal(8, 3)

        # Sleep: glucose slowly rises
        if 0 <= hour < 6:
            activity = "Sleep"
            glucose_change = np.random.normal(3, 4)

        # Apply change with mean reversion toward 100
        reversion = (100 - current_glucose) * 0.1
        current_glucose += glucose_change + reversion
        current_glucose = max(40, min(380, current_glucose))  # realistic bounds

        # Add some noise
        glucose_reading = round(current_glucose + np.random.normal(0, 3), 1)
        glucose_reading = max(40, min(380, glucose_reading))

        records.append({
            "datetime": timestamp,
            "glucose_mgdl": glucose_reading,
            "carbs_g": carbs,
            "insulin_units": insulin,
            "activity": activity
        })

    df = pd.DataFrame(records)

    # ---- Data Cleaning (as described in report) ----
    # Remove duplicates
    df.drop_duplicates(subset=["datetime"], inplace=True)

    # Remove missing values
    df.dropna(inplace=True)

    # Remove outliers using IQR method
    Q1 = df["glucose_mgdl"].quantile(0.25)
    Q3 = df["glucose_mgdl"].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    df = df[(df["glucose_mgdl"] >= lower) & (df["glucose_mgdl"] <= upper)]

    # Add derived columns
    df["date"] = df["datetime"].dt.date
    df["hour"] = df["datetime"].dt.hour
    df["day_of_week"] = df["datetime"].dt.day_name()
    df["time_of_day"] = df["hour"].apply(categorise_time)
    df["glucose_zone"] = df["glucose_mgdl"].apply(classify_glucose)

    df.reset_index(drop=True, inplace=True)
    return df


def categorise_time(hour):
    if 6 <= hour < 12:
        return "Morning"
    elif 12 <= hour < 17:
        return "Afternoon"
    elif 17 <= hour < 21:
        return "Evening"
    else:
        return "Night"


def classify_glucose(value):
    """Classify glucose per ADA 2018 guidelines."""
    if value < 70:
        return "Hypoglycaemia"
    elif value <= 180:
        return "Normoglycaemia"
    else:
        return "Hyperglycaemia"


if __name__ == "__main__":
    df = generate_diabetes_dataset(n_days=90)
    df.to_csv("diabetes_data.csv", index=False)
    print(f"Dataset generated: {len(df)} records")
    print(df.head(10).to_string())
    print("\nGlucose Zone Distribution:")
    print(df["glucose_zone"].value_counts())
