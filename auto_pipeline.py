import os
from datetime import datetime

print("=" * 50)
print("GERMAN AUTO MARKET PIPELINE START")
print("=" * 50)

# =========================
# Step 1: Crawl latest data
# =========================

print("\n[1] Running crawler...")
os.system("python crawler.py")

# =========================
# Step 2: Update database
# =========================

print("\n[2] Updating database...")
os.system("python database.py")

# =========================
# Step 3: Data analysis
# =========================

print("\n[3] Running analysis...")
os.system("python analysis.py")

# =========================
# Step 4: Generate charts
# =========================

print("\n[4] Generating dashboard...")
os.system("python dashboard.py")

# =========================
# Step 5: Trend analysis
# =========================

print("\n[5] Running trend analysis...")
os.system("python trend_analysis.py")

# =========================
# Step 6: Price forecasting
# =========================

print("\n[6] Running prediction model...")
os.system("python predict_price.py")

# =========================
# Step 7: Generate report
# =========================

print("\n[7] Generating Excel report...")
os.system("python report_generator.py")

# =========================
# Finished
# =========================

print("\n" + "=" * 50)
print("PIPELINE FINISHED SUCCESSFULLY")
print("=" * 50)