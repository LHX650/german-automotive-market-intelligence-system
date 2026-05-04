import pandas as pd
import sqlite3
from datetime import datetime

# 读取爬虫数据
df = pd.read_csv("golf_demo.csv")

# 添加采集日期
df["crawl_date"] = datetime.now().strftime("%Y-%m-%d")

# 连接数据库
conn = sqlite3.connect("german_car_market.db")

# 保存数据
df.to_sql(
    "vw_golf_market",
    conn,
    if_exists="append",
    index=False
)

print("数据成功写入数据库！")

# 查看数据库中的数据量
query = """
SELECT COUNT(*) as total_rows
FROM vw_golf_market
"""

result = pd.read_sql(query, conn)

print(result)

conn.close()