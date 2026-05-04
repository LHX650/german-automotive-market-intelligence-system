from openpyxl import Workbook
from openpyxl.drawing.image import Image
import pandas as pd
import sqlite3
from datetime import datetime
import os

# ============================
# 读取数据库
# ============================

conn = sqlite3.connect("german_car_market.db")

df = pd.read_sql(
    "SELECT * FROM vw_golf_market",
    conn
)

conn.close()

# ============================
# 创建Excel
# ============================

wb = Workbook()

# ============================
# Sheet 1: Raw Data
# ============================

ws1 = wb.active
ws1.title = "Raw Data"

# 写入表头
ws1.append(df.columns.tolist())

# 写入数据
for row in df.itertuples(index=False):
    ws1.append(list(row))

# ============================
# Sheet 2: Dashboard
# ============================

ws2 = wb.create_sheet("Dashboard")

ws2["A1"] = "German Automobile Market Dashboard"

# ============================
# 插入图片函数
# ============================

def add_image(sheet, img_path, cell, width, height):

    if os.path.exists(img_path):

        img = Image(img_path)

        img.width = width
        img.height = height

        sheet.add_image(img, cell)

        print(f"已插入: {img_path}")

    else:
        print(f"图片不存在: {img_path}")

# ============================
# 插入所有图表
# ============================

add_image(
    ws2,
    "price_distribution.png",
    "A3",
    500,
    300
)

add_image(
    ws2,
    "fuel_distribution.png",
    "H3",
    400,
    300
)

add_image(
    ws2,
    "price_trend.png",
    "A20",
    600,
    300
)

add_image(
    ws2,
    "price_forecast.png",
    "A38",
    600,
    300
)

# ============================
# 自动生成文件名
# ============================

filename = f"German_Auto_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

wb.save(filename)

print(f"\n报告生成成功: {filename}")