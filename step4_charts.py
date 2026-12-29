import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import spearmanr

sns.set_theme(style="whitegrid")

seats = pd.read_csv("outputs/seats_by_party.csv")
top = seats.groupby("Party")["seats"].sum().nlargest(6).index
table = seats[seats["Party"].isin(top)].pivot(index="Year", columns="Party", values="seats")
table.plot(kind="bar", figsize=(10, 5))
plt.title("Seats won by the six largest parties")
plt.ylabel("Seats")
plt.tight_layout()
plt.savefig("outputs/seats.png", dpi=150)
plt.close()

close = pd.read_csv("outputs/close_seats.csv")
plt.figure(figsize=(8, 4))
sns.barplot(data=close, x="Year", y="close_seats", color="#4c72b0")
plt.title("Seats won by less than 5 points")
plt.tight_layout()
plt.savefig("outputs/close.png", dpi=150)
plt.close()

df = pd.read_csv("outputs/clean_results.csv")
win = df[(df["Position"] == 1) & (df["Year"] == df["Year"].max())]
win = win.dropna(subset=["Turnout_Percentage", "Margin_Percentage"])
plt.figure(figsize=(8, 5))
sns.regplot(data=win, x="Turnout_Percentage", y="Margin_Percentage")
plt.title("Turnout against winning margin, latest election")
plt.tight_layout()
plt.savefig("outputs/turnout_margin.png", dpi=150)
plt.close()

rho, p = spearmanr(win["Turnout_Percentage"], win["Margin_Percentage"])
print(f"Spearman rho = {rho:.2f}, p-value = {p:.4f}, seats = {len(win)}")
