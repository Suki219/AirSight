import pandas as pd

df = pd.read_csv('./data/data.csv', header=None)

# 设置列名
columns = ['城市名称', '日期', 'AQI指数', '质量等级', '当天AQI排名', 'PM2.5', 'PM10', '二氧化氮', '二氧化硫', '一氧化碳', '臭氧']
df.columns = columns

# 保存为 Excel 文件
df.to_excel('./data/空气指标数据.xlsx', index=False, sheet_name='空气质量数据')
