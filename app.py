import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import re

# =========================
# 页面标题
# =========================

st.title("German Automotive Market Intelligence Dashboard")

st.markdown("Real-time German used car market analytics system")

# =========================
# 读取数据库
# =========================

conn = sqlite3.connect("german_car_market.db")

df = pd.read_sql(
    "SELECT * FROM vw_golf_market",
    conn
)

conn.close()

# =========================
# 清洗价格
# =========================

def clean_price(price):

    if pd.isna(price):
        return None

    nums = re.findall(r'\d+', str(price))

    if nums:
        return int("".join(nums))

    return None

df["price_clean"] = df["price"].apply(clean_price)

df = df.dropna(subset=["price_clean"])

# =========================
# 数据概览
# =========================

st.header("Market Overview")

st.write(df.head())

# =========================
# 品牌平均价格
# =========================

st.header("Average Price Analysis")

if "brand" in df.columns:

    brand_avg = df.groupby("brand")["price_clean"].mean()

    fig, ax = plt.subplots()

    brand_avg.plot(kind="bar", ax=ax)

    ax.set_ylabel("Price (€)")
    ax.set_title("Average Price by Brand")

    st.pyplot(fig)

# =========================
# 燃料占比
# =========================

st.header("Fuel Type Distribution")

fuel_counts = df["fuel"].value_counts()

fig2, ax2 = plt.subplots()

fuel_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax2
)

ax2.set_ylabel("")

st.pyplot(fig2)

# =========================
# 价格趋势
# =========================

st.header("Price Trend")

if "crawl_date" in df.columns:

    trend = df.groupby("crawl_date")["price_clean"].mean()

    fig3, ax3 = plt.subplots()

    trend.plot(marker="o", ax=ax3)

    ax3.set_ylabel("Average Price (€)")

    st.pyplot(fig3)

# =========================
# 数据下载
# =========================

csv = df.to_csv(index=False)

st.download_button(
    label="Download Data CSV",
    data=csv,
    file_name="german_car_market.csv",
    mime="text/csv"
)
