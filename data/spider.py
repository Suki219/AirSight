import requests
import csv
from bs4 import BeautifulSoup

class Spider:
    def __init__(self, city_name, real_name):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
        }
        self.f = open("./data/data.csv", "a", encoding="utf-8", newline="")
        self.writer = csv.DictWriter(
            self.f, ["city", "date", "aqi", "level", "rank", "pm25", "pm10", "no2", "so2", "co", "o3"]
        )
        self.city_name = city_name
        self.real_name = real_name

    def send_request(self, city_name, year, month):
        url = f"https://www.tianqihoubao.com/aqi/{city_name}-{year}{month}.html"
        print(url)
        response = requests.get(url, headers=self.headers)
        return response.text
    
    def parse_html(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        tr = soup.find_all('tr')
        for item in tr[1:]:
            td = item.find_all('td')
            data_dict = {
                "city": self.real_name,             # 城市名称
                "date": td[0].get_text().strip(),   # 日期
                "aqi": td[1].get_text().strip(),    # AQI 指数
                "level": td[2].get_text().strip(),  # 质量等级        
                "rank": td[3].get_text().strip(),   # 当天 AQI 排名
                "pm25": td[4].get_text().strip(),   # PM2.5
                "pm10": td[5].get_text().strip(),   # PM10
                "no2": td[6].get_text().strip(),    # 二氧化氮
                "so2": td[7].get_text().strip(),    # 二氧化硫
                "co": td[8].get_text().strip(),     # 一氧化碳
                "o3": td[9].get_text().strip()      # 臭氧
            }
            self.save_data(data_dict)
    
    def save_data(self, data_dict):
        self.writer.writerow(data_dict)

    def run(self):
        # 爬数据的时间范围
        for year in range(2021, 2026):  # 2021-2025 
            for month in range(1, 13):  # 1-12
                month = f"{month:02d}"
                response = self.send_request(self.city_name, year, month)
                self.parse_html(response)


if __name__ == "__main__":
    # 要爬的城市
    city_dict = {
        "beijing": "北京", 
        "shanghai": "上海", 
        "guangzhou": "广州", 
        "shenzhen": "深圳",
        "wuhan": "武汉",
        "hangzhou": "杭州",
        "nanjing": "南京",
        "chongqing": "重庆",
        "xian": "西安"
    }
    for k, v in city_dict.items():
        spider = Spider(k, v)
        spider.run()
    
    
    
    
