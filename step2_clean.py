import sqlite3
import pandas as pd

df = pd.read_csv("data/maharashtra.csv", low_memory=False)
need = ["Year", "Poll_No", "Constituency_Name", "Candidate", "Party",
        "Position", "Votes", "Vote_Share_Percentage",
        "Margin_Percentage", "Turnout_Percentage"]
missing = [c for c in need if c not in df.columns]
if missing:
    raise SystemExit(f"Columns not found: {missing}")

df = df[need]
df = df[df["Poll_No"] == 0]
df = df[df["Year"] >= 2009]
df = df.dropna(subset=["Constituency_Name", "Party", "Votes", "Position"])
df = df.drop_duplicates()
df["Constituency_Name"] = df["Constituency_Name"].str.strip().str.upper()

winners = df[df["Position"] == 1]
print(winners.groupby("Year").size())

with sqlite3.connect("elections.db") as db:
    df.to_sql("results", db, if_exists="replace", index=False)

df.to_csv("outputs/clean_results.csv", index=False)
print("Saved rows:", len(df))
