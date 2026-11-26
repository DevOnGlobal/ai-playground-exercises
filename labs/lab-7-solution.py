"""Reference solution for Lab 7. Run from the lab folder: python _trainer/solution.py"""
import pandas as pd
raw = pd.read_csv("data/outages.csv")
print("raw rows:", len(raw))
df = raw.drop_duplicates().copy()
print("after duplicates:", len(df))
df["start_time"] = pd.to_datetime(df["start_time"]); df["end_time"] = pd.to_datetime(df["end_time"])
df = df[df["end_time"] >= df["start_time"]].copy()
print("after bad times:", len(df))
df["region"] = df["region"].str.strip().str.title()
df.loc[df["customers_affected"] > 100000, "customers_affected"] = float("nan")
df["duration_h"] = (df["end_time"] - df["start_time"]).dt.total_seconds() / 3600
print("missing customers:", int(df["customers_affected"].isna().sum()))
print(df["region"].value_counts().sort_index().to_dict())
print("Q1 median duration h:", df.groupby("region")["duration_h"].median().round(2).to_dict())
print("Q2 weather share %:", round((df["cause"] == "Weather").mean() * 100, 1))
print("Q3 customers by region:", df.groupby("region")["customers_affected"].sum().astype(int).to_dict())
print("Q3b peak month:", df["start_time"].dt.month_name().value_counts().idxmax(), df["start_time"].dt.month.value_counts().max())
df.to_csv("data/outages_clean.csv", index=False)
