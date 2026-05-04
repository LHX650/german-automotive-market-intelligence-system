from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import time

# =========================
# 配置车型
# =========================

cars = [

    {
        "brand": "Volkswagen",
        "model": "Golf",
        "url": "https://www.autoscout24.de/lst/volkswagen/golf"
    },

    {
        "brand": "BMW",
        "model": "3-series",
        "url": "https://www.autoscout24.de/lst/bmw/3-series"
    },

    {
        "brand": "Tesla",
        "model": "model-3",
        "url": "https://www.autoscout24.de/lst/tesla/model-3"
    }

]

# =========================
# 保存所有数据
# =========================

all_data = []

# =========================
# 开始爬虫
# =========================

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    for car in cars:

        print(f"\n正在抓取: {car['brand']} {car['model']}")

        try:

            page.goto(
                car["url"],
                timeout=60000
            )

            time.sleep(5)

            soup = BeautifulSoup(
                page.content(),
                "html.parser"
            )

            listings = soup.find_all("article")

            count = 0

            for item in listings:

                try:

                    title = item.get_text(" ", strip=True)

                    link_tag = item.find("a")

                    link = None

                    if link_tag:

                        href = link_tag.get("href")

                        if href:

                            if href.startswith("/"):

                                link = "https://www.autoscout24.de" + href

                            else:
                                link = href

                    price = None

                    text = item.get_text(" ", strip=True)

                    import re

                    price_match = re.search(
                        r'(\d[\d.,]*)\s*€',
                        text
                    )

                    if price_match:
                        price = price_match.group(1) + " €"

                    fuel = None

                    fuels = [
                        "Diesel",
                        "Benzin",
                        "Elektro",
                        "Hybrid"
                    ]

                    for f in fuels:
                        if f in text:
                            fuel = f
                            break

                    all_data.append({

                        "brand": car["brand"],
                        "model": car["model"],
                        "title": title,
                        "price": price,
                        "fuel": fuel,
                        "link": link

                    })

                    count += 1

                    if count >= 30:
                        break

                except:
                    continue

        except Exception as e:

            print("抓取失败:", e)

    browser.close()

# =========================
# 保存CSV
# =========================

df = pd.DataFrame(all_data)

print(df.head())

df.to_csv(
    "german_market_all_brands.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n所有品牌数据已保存")