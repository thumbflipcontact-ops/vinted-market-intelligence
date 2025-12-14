import pandas as pd

# Load analyzed best-sellers
df = pd.read_csv("vinted_games_bestsellers.csv")

# ----------------------------
# Pricing automation logic
# ----------------------------
def recommended_price(price):
    if price <= 5:
        return round(price * 1.25, 2)
    elif price <= 15:
        return round(price * 1.15, 2)
    elif price <= 30:
        return round(price * 1.10, 2)
    else:
        return round(price * 1.05, 2)

df["prix_recommande"] = df["prix"].apply(recommended_price)

# ----------------------------
# Inventory / sourcing decision
# ----------------------------
df["decision_stock"] = df["prix"].apply(
    lambda p: "🔥 Acheter / Lister" if p <= 20 else "⏳ Surveiller"
)

# ----------------------------
# Save automation output
# ----------------------------
df.to_csv("vinted_games_automation.csv", index=False, encoding="utf-8-sig")

print("🤖 Automation completed successfully")
print("📁 File created: vinted_games_automation.csv")
