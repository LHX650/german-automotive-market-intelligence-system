import schedule
import time
import os

# 定义任务
def job():

    print("开始执行每周更新任务...")

    # 运行爬虫
    os.system("python crawler.py")

    # 运行分析
    os.system("python analysis.py")

    # 更新数据库
    os.system("python database.py")

    print("本次数据更新完成！")


schedule.every(6).hours.do(job)

print("自动更新系统已启动...")

# 持续运行
while True:

    schedule.run_pending()

    time.sleep(60)