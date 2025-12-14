import pandas as pd

df = pd.read_csv("vinted_games_raw.csv")

# Clean prices
df["prix"] = df["prix"].astype(float)

# Demand proxy:
# cheaper items + frequent presence = higher demand
df["score_demande"] = (1 / df["prix"]).round(4)

# Rank best-selling products
bestsellers = df.sort_values("score_demande", ascending=False)

bestsellers.to_csv("vinted_games_bestsellers.csv", index=False)

print("🏆 TOP 10 BEST-SELLING GAMES")
print(bestsellers.head(10))
