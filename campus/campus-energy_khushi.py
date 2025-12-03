# Name: Khushi  , Roll no : 2501060059 , Class :BCA-Secton b
print("WELCOME To Campus Energy Dashabord")

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import os

# ---------- SAMPLE DATA (REPLACES CSVs) ----------
def generate_sample_data():
    buildings = ["Library", "Admin", "Hostel", "Canteen"]
    start = datetime(2024, 1, 1)
    end = datetime(2024, 1, 31)

    all_rows = []
    current = start
    while current <= end:
        for b in buildings:
            kwh = np.random.randint(100, 500)  # random usage
            all_rows.append([b, current, kwh])
        current += timedelta(hours=1)

    df = pd.DataFrame(all_rows, columns=["Building", "Timestamp", "kWh"])
    return df

# ---------- CLEANING ----------
def clean_data(df):
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df = df.dropna()
    return df

# ---------- DAILY & WEEKLY AGGREGATION ----------
def calculate_daily_totals(df):
    return df.set_index("Timestamp").groupby("Building").resample("D")["kWh"].sum()

def calculate_weekly_aggregates(df):
    return df.set_index("Timestamp").groupby("Building").resample("W")["kWh"].sum()

def building_summary(df):
    return df.groupby("Building")["kWh"].agg(["mean", "min", "max", "sum"])

# ---------- OOP CLASSES ----------
class MeterReading:
    def __init__(self, timestamp, kwh):
        self.timestamp = timestamp
        self.kwh = kwh

class Building:
    def __init__(self, name):
        self.name = name
        self.readings = []

    def add_reading(self, reading):
        self.readings.append(reading)

    def calculate_total_consumption(self):
        return sum(r.kwh for r in self.readings)

class BuildingManager:
    def __init__(self):
        self.buildings = {}

    def add_reading(self, building_name, timestamp, kwh):
        if building_name not in self.buildings:
            self.buildings[building_name] = Building(building_name)
        self.buildings[building_name].add_reading(MeterReading(timestamp, kwh))

# ---------- VISUALIZATION ----------
def create_dashboard(df):
    fig, axs = plt.subplots(3, 1, figsize=(10, 15))

    # Trend line
    for b in df["Building"].unique():
        subset = df[df["Building"] == b]
        axs[0].plot(subset["Timestamp"], subset["kWh"], label=b)
    axs[0].set_title("Daily Trend")
    axs[0].legend()

    # Weekly averages
    weekly = calculate_weekly_aggregates(df).reset_index()
    avg_weekly = weekly.groupby("Building")["kWh"].mean()
    axs[1].bar(avg_weekly.index, avg_weekly.values)
    axs[1].set_title("Average Weekly Usage")

    # Scatter plot
    axs[2].scatter(df["Timestamp"], df["kWh"], s=5)
    axs[2].set_title("Peak Hour Consumption Scatter")

    plt.tight_layout()
    plt.savefig("dashboard.png")

# ---------- SUMMARY EXPORT ----------
def save_summary(df, summary_df):
    os.makedirs("output", exist_ok=True)
    df.to_csv("output/cleaned_energy_data.csv", index=False)
    summary_df.to_csv("output/building_summary.csv")

    total = df["kWh"].sum()
    top_building = summary_df["sum"].idxmax()
    peak_time = df.loc[df["kWh"].idxmax(), "Timestamp"]

    with open("output/summary.txt", "w") as f:
        f.write(f"Total campus consumption: {total}")
        f.write(f"Highest-consuming building: {top_building}")
        f.write(f"Peak load time: {peak_time}")

# ---------- MAIN ----------
def main():
    df = generate_sample_data()
    df = clean_data(df)
    daily = calculate_daily_totals(df)
    weekly = calculate_weekly_aggregates(df)
    summary = building_summary(df)
    create_dashboard(df)
    save_summary(df, summary)
    print("Processing complete. Outputs saved in ./output/")

main()
