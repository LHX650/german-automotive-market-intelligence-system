import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 读取数据
# =========================

df = pd.read_csv("german_market_all_brands.csv")

# =========================
# 清洗价格
# =========================

def clean_price(price):

    if pd.isna(price):
        return None

    import re

    nums = re.findall(r'\d+', str(price))

    if nums:
        return int("".join(nums))

    return None


df["price_clean"] = df["price"].apply(clean_price)

df = df.dropna(subset=["price_clean"])

# =========================
# 1. 品牌均价分析
# =========================

brand_avg = df.groupby("brand")["price_clean"].mean().sort_values(ascending=False)

print("\n品牌平均价格：")
print(brand_avg)

plt.figure()
brand_avg.plot(kind="bar")
plt.title("Average Price by Brand")
plt.ylabel("Price (€)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("brand_comparison.png")

# =========================
# 2. 燃料结构分析
# =========================

fuel_counts = df["fuel"].value_counts()

print("\n燃料分布：")
print(fuel_counts)

plt.figure()
fuel_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Fuel Type Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("fuel_analysis.png")

# =========================
# 3. 商业结论输出
# =========================

top_brand = brand_avg.index[0]
low_brand = brand_avg.index[-1]

print("\n=========================")
print("BUSINESS INSIGHT")
print("=========================")

print(f"Most expensive brand: {top_brand}")
print(f"Lowest priced brand: {low_brand}")

print("\nInsight:")

print(
    f"""
    {top_brand} is the most expensive brand in the dataset,
    while {low_brand} represents the most affordable segment.

    This indicates a clear market segmentation between premium and budget vehicles.
    """
)