# 🌍 AirSight: City Air Quality Analytics Dashboard 

> 一个全面的、多页面的分析仪表盘，用于可视化和分析城市空气质量，提供趋势分析、对比和异常检测等功能。

## 🗂️ 项目结构

```
Data_Analysis_Visualization
├─ 📁assets
│  ├─ 📄page0_AQI由大到小.png
│  ├─ 📄page0_AQI由小到大.png
│  ├─ 📄page0_PM10由大到小.png
│  ├─ 📄page0_PM25由大到小.png
│  ├─ 📄page1_四个城市对比.png
│  ├─ 📄page1_深圳单个城市.png
│  ├─ 📄page1_西安单个城市.png
│  ├─ 📄page2_北京AQI超过200筛选.png
│  ├─ 📄page2_北京PM10与AQI的关系.png
│  ├─ 📄page2_北京PM25与AQI的关系.png
│  ├─ 📄page2_北京二氧化氮与AQI的关系.png
│  ├─ 📄page2_北京臭氧与AQI的关系.png
│  ├─ 📄page3_杭州PM25热力图箱线图星期分布.png
│  ├─ 📄page3_武汉年度季节性曲线热力图.png
│  ├─ 📄page3_深圳年度季节性曲线热力图.png
│  ├─ 📄page3_重庆PM25热力图箱线图星期分布.png
│  ├─ 📄page4_不同城市AQI对比.png
│  ├─ 📄page4_不同城市PM25对比.png
│  ├─ 📄page4_不同城市二氧化氮对比.png
│  ├─ 📄page4_不同城市综合能力雷达图.png
│  ├─ 📄page5_武汉污染物相关性矩阵pearson.png
│  ├─ 📄page5_武汉污染物相关性矩阵spearman.png
│  ├─ 📄page5_西安污染物相对强度.png
│  ├─ 📄page6_北京2025年AQI指数日历图.png
│  ├─ 📄page6_北京2025年PM25日历图.png
│  ├─ 📄page6_武汉滑窗异常点检测.png
│  ├─ 📄page6_武汉滑窗异常点检测曲线.png
│  ├─ 📄部分页面展示1.png
│  ├─ 📄部分页面展示2.png
│  └─ 📄部分页面展示3.png
├─ 📁data
│  ├─ 📄csv2excel.py
│  ├─ 📄data.csv
│  ├─ 📄spider.py
│  ├─ 📄天气后报demo.html
│  └─ 📄空气指标数据.xlsx
├─ 📁pages
│  ├─ 📄1_总览_Dashboard.py
│  ├─ 📄2_原始数据浏览器.py
│  ├─ 📄3_趋势与季节性.py
│  ├─ 📄4_城市对比与排名.py
│  ├─ 📄5_污染物结构与相关性.py
│  └─ 📄6_日历与异常检测.py
├─ 📁src
│  ├─ 📁__pycache__
│  │  ├─ 📄charts.cpython-311.pyc
│  │  ├─ 📄data.cpython-311.pyc
│  │  ├─ 📄filters.cpython-311.pyc
│  │  ├─ 📄metrics.cpython-311.pyc
│  │  └─ 📄style.cpython-311.pyc
│  ├─ 📄charts.py
│  ├─ 📄data.py
│  ├─ 📄filters.py
│  ├─ 📄metrics.py
│  └─ 📄style.py
├─ 📄app.py
├─ 📄DVAM_Contribution_Sheet.pdf
├─ 📄LICENSE
├─ 📄README.md
├─ 📄requirements.txt
├─ 📄Technical_Documents.md
└─ 📄Technical_Documents.pdf
```

## 📝 项目简介

本项目的最终成果是基于 **Streamlit** 构建的 **多页面** 数据仪表盘，主要包含以下几个功能模块：

- 📊 **总览页面**：展示关键的空气质量指标（如平均 AQI、优良天数比例等）。
- 🔎 **原始数据浏览器**：用于筛选、排序和查看详细的原始空气质量数据。
- 📈 **趋势与季节性分析**：展示空气质量的年度变化、季节性趋势等。
- 🏙️ **城市对比与排名**：比较不同城市的空气质量，并生成排名。
- 🧪 **污染物结构与相关性**：展示污染物的组成和相互关联性。
- 🗓️ **日历与异常检测**：通过日历热力图展示污染趋势，并进行异常检测。

通过这些功能模块，用户可以灵活地对不同城市的空气质量数据进行分析，发现空气质量的变化趋势、识别潜在的异常情况，并作出相应的决策。

技术文档请查看 [Technical_Documents](./Technical_Documents.pdf)，部分可视化展示如下：

![部分页面展示1](./assets/部分页面展示1.png)
![部分页面展示2](./assets/部分页面展示2.png)
![部分页面展示3](./assets/部分页面展示3.png)

## 🛠️ 依赖项
具体见 [requirements.txt](./requirements.txt)，主要包括但不限于：
- Python 3.10
- Streamlit
- Pandas
- NumPy
- Plotly
- etc.

## 🚀 运行项目

终端运行以下命令启动仪表盘：

```bash
streamlit run app.py
```

## 👥 团队成员
- 陈静婷 2501212921
- 黄宝仪 2501212911
- 雷涵越 2501212927

## 📘 参考文献
- [Python 官方文档](https://www.python.org/)
- [Streamlit 官方文档](https://docs.streamlit.io/)
- [Pandas 官方文档](https://pandas.pydata.org/docs/)
- [NumPy 官方文档](https://numpy.org/doc/)
- [Plotly 官方文档](https://plotly.com/python/)

## 📜 许可证

本项目使用 **MIT 许可证**，具体内容请查看 [LICENSE](./LICENSE) 文件。
