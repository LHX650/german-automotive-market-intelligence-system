import pandas as pd
import matplotlib.pyplot as plt
import re

# 读取数据
df = pd.read_csv("golf_demo.csv")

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
# 价格分布图
# ----------------------------

plt.figure(figsize=(10, 6))

plt.hist(df["price_clean"], bins=20)

plt.xlabel("Price (€)")
plt.ylabel("Number of Cars")
plt.title("Volkswagen Golf Price Distribution")

plt.savefig("price_distribution.png")

print("价格分布图已保存")

# ----------------------------
# 燃料占比图
# ----------------------------

fuel_counts = df["fuel"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    fuel_counts,
    labels=fuel_counts.index,
    autopct='%1.1f%%'
)

plt.title("Fuel Type Distribution")

plt.savefig("fuel_distribution.png")

print("燃料占比图已保存")