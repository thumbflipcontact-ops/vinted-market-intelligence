from playwright.sync_api import sync_playwright
import pandas as pd
import time
import re

URL = "https://www.vinted.com/catalog/3026-jeux"

# UI labels to ignore
BAD_LABELS = [
    "Enlevé !",
    "Réservé",
    "Nouveau",
    "Très bon état",
    "Bon état",
    "Satisfaisant"
]

def scrape_games():
    data = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL, timeout=60000)

        # Accept cookies if present
        try:
            page.click("button:has-text('Accept')")
            time.sleep(2)
        except:
            pass

        # Wait for product cards
        page.wait_for_selector("[data-testid='grid-item']", timeout=20000)

        # Scroll to load products
        for _ in range(4):
            page.mouse.wheel(0, 4000)
            time.sleep(2)

        items = page.query_selector_all("[data-testid='grid-item']")
        print(f"🔎 Products found: {len(items)}")

        for item in items[:50]:
            try:
                text = item.inner_text()
                lines = [l.strip() for l in text.split("\n") if l.strip()]

                # ----------------------------
                # Extract price
                # ----------------------------
                price_match = re.search(r"(\d+(?:[.,]\d+)?)\s?€", text)
                if not price_match:
                    continue
                price = float(price_match.group(1).replace(",", "."))

                # ----------------------------
                # Extract product title
                # ----------------------------
                title = None
                for line in lines:
                    if "€" in line:
                        continue
                    if line in BAD_LABELS:
                        continue
                    if line.replace(".", "").isdigit():
                        continue
                    if len(line) < 5:
                        continue
                    title = line
                    break

                if not title:
                    continue

                data.append({
                    "produit": title,
                    "prix": price
                })

            except:
                continue

        browser.close()

    df = pd.DataFrame(data)

    if df.empty:
        print("❌ No data scraped")
    else:
        # UTF-8 with BOM → Excel friendly
        df.to_csv("vinted_games_raw.csv", index=False, encoding="utf-8-sig")
        print(f"✅ Data saved: {len(df)} rows")

scrape_games()
