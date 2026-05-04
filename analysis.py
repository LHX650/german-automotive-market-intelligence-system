import pandas as pd
import re

# 读取数据
df = pd.read_csv("golf_demo.csv")

# 查看前几行
print(df.head())

# ----------------------------
# 清洗价格
# ----------------------------

def clean_price(price):

    if pd.isna(price):
        return None

    # 提取数字
    numbers = re.findall(r'\d+', str(price))

    if numbers:
        return int("".join(numbers))

    return None

df["price_clean"] = df["price"].apply(clean_price)

# 删除空价格
df = df.dropna(subset=["price_clean"])

# ----------------------------
# 价格统计
# ----------------------------

min_price = df["price_clean"].min()
max_price = df["price_clean"].max()
avg_price = round(df["price_clean"].mean(), 2)

print("\n====== 市场价格分析 ======")

print(f"最低价格: €{min_price}")
print(f"平均价格: €{avg_price}")
print(f"最高价格: €{max_price}")

# ----------------------------
# 燃料统计
# ----------------------------

fuel_stats = df["fuel"].value_counts()

print("\n====== 燃料类型统计 ======")
print(fuel_stats)

# ----------------------------
# 保存分析结果
# ----------------------------

summary = {
    "最低价格": [min_price],
    "平均价格": [avg_price],
    "最高价格": [max_price]
}

summary_df = pd.DataFrame(summary)

summary_df.to_csv(
    "market_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n分析结果已保存 market_summary.csv")