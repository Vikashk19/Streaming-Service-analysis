"""Reproducible Python EDA for Streaming Service Analysis."""
import pandas as pd

df = pd.read_csv("streaming_service_data.csv")
print(f"Users: {len(df):,} | Columns: {df.shape[1]} | Nulls: {df.isnull().sum().sum()}")
print(f"Estimated MRR: ${df['Monthly_Price'].sum():,.2f}")
print(f"Avg Watch Hours: {df['Watch_Hours'].mean():.2f} | Avg Rating: {df['Average_Rating_Given'].mean():.2f}")
print("\nBy Genre:")
print(df.groupby("Favorite_Genre").agg(users=("User_ID","count"), avg_watch=("Watch_Hours","mean"), avg_rating=("Average_Rating_Given","mean")).round(2).sort_values("avg_watch", ascending=False))
print("\nBy Country:")
print(df.groupby("Country").agg(users=("User_ID","count"), avg_watch=("Watch_Hours","mean"), avg_price=("Monthly_Price","mean")).round(2).sort_values("avg_watch", ascending=False))
print("\nBy Watch Time:")
print(df["Primary_Watch_Time"].value_counts())
