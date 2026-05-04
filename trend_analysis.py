import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import re

# ----------------------------
# 连接数据库
# ----------------------------

conn = sqlite3.connect("german_car_market.db")

# 读取数据
query = """
SELECT *
FROM vw_golf_market
"""

df = pd.read_sql(query, conn)

conn.close()

# ----------------------------
# 清洗价格
# ----------------------------

def clean_price(price):

    if pd.isna(price):
        return None

    numbers = re.findall(r'\d+', str(price))

    if numbers:
        return int("".join(numbers))

    return None

df["price_clean"] = df["price"].apply(clean_price)

df = df.dropna(subset=["price_clean"])

# ----------------------------
# 每日平均价格
# ----------------------------

trend = df.groupby("crawl_date")["price_clean"].mean()

trend = trend.reset_index()

print(trend)

# ----------------------------
# 绘制趋势图
# ----------------------------

plt.figure(figsize=(10, 6))

plt.plot(
    trend["crawl_date"],
    trend["price_clean"],
    marker='o'
)

plt.xlabel("Date")
plt.ylabel("Average Price (€)")
plt.title("Volkswagen Golf Daily Average Price Trend")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("price_trend.png")

print("价格趋势图已保存")