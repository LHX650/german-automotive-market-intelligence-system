import sqlite3
import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt
import re

# 读取数据库
conn = sqlite3.connect("german_car_market.db")
df = pd.read_sql("SELECT crawl_date, price FROM vw_golf_market", conn)
conn.close()

# 清洗价格
def clean_price(price):
    if pd.isna(price):
        return None
    nums = re.findall(r'\d+', str(price))
    return int("".join(nums)) if nums else None

df['price_clean'] = df['price'].apply(clean_price)
df = df.dropna(subset=['price_clean'])

# 计算每日平均价格
trend = df.groupby('crawl_date')['price_clean'].mean().reset_index()
trend.columns = ['ds', 'y']  # Prophet要求列名 ds, y

# 训练模型
m = Prophet(daily_seasonality=True)
m.fit(trend)

# 预测未来7天
future = m.make_future_dataframe(periods=7)
forecast = m.predict(future)

# 绘制预测图
fig1 = m.plot(forecast)
plt.title("Volkswagen Golf 7-Day Price Forecast")
plt.savefig("price_forecast.png")
print("预测图已保存 price_forecast.png")

# 查看未来7天预测
print(forecast[['ds','yhat','yhat_lower','yhat_upper']].tail(7))