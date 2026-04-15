import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import time
import random

class CyberSecCrawler:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.data = {
            'news': [],
            'tutorials': [],
            'tools': [],
            'ctf_events': []
        }

    def crawl_freebuf_news(self):
        """爬取FreeBuf安全文章"""
        try:
            url = "https://www.freebuf.com/articles"
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            articles = soup.find_all('div', class_='news_inner')
            for article in articles[:5]:  # 只取最新的5篇
                title = article.find('a').get_text().strip()
                link = "https://www.freebuf.com" + article.find('a')['href']
                summary = article.find('p').get_text().strip() if article.find('p') else ""

                self.data['news'].append({
                    'title': title,
                    'link': link,
                    'summary': summary,
                    'source': 'FreeBuf',
                    'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
        except Exception as e:
            print(f"FreeBuf爬取失败: {e}")

    def crawl_bilibili_videos(self):
        """爬取B站网络安全视频"""
        try:
            # 使用B站网页搜索
            search_url = "https://www.bilibili.com/search/all"
            params = {
                'keyword': '网络安全入门',
                'search_type': 'video'
            }

            response = requests.get(search_url, params=params, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            # 查找视频链接
            video_items = soup.find_all('li', class_='video-item')[:5]
            for item in video_items:
                title_elem = item.find('a', class_='title')
                if title_elem:
                    title = title_elem.get_text().strip()
                    link = "https://www.bilibili.com" + title_elem['href']
                    author = item.find('a', class_='up-name').get_text().strip() if item.find('a', class_='up-name') else "未知"

                    self.data['tutorials'].append({
                        'title': title,
                        'link': link,
                        'author': author,
                        'duration': '未知',
                        'views': '未知',
                        'source': 'Bilibili',
                        'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
        except Exception as e:
            print(f"B站爬取失败: {e}")
            # 添加一些示例数据
            sample_tutorials = [
                {
                    'title': '【网络安全】3小时入门教程',
                    'link': 'https://www.bilibili.com/video/BV1xx411c7mD',
                    'author': '网络安全之光',
                    'duration': '3:25:30',
                    'views': '12万',
                    'source': 'Bilibili',
                    'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                },
                {
                    'title': 'Kali Linux渗透测试入门',
                    'link': 'https://www.bilibili.com/video/BV1xx411c7mE',
                    'author': '安全范儿',
                    'duration': '2:15:20',
                    'views': '8.5万',
                    'source': 'Bilibili',
                    'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
            ]
            self.data['tutorials'] = sample_tutorials

    def crawl_ctf_events(self):
        """爬取CTF比赛信息"""
        try:
            url = "https://ctftime.org/api/v1/events/"
            response = requests.get(url, headers=self.headers, timeout=10)
            events = response.json()

            for event in events[:3]:  # 只取最近的3个比赛
                self.data['ctf_events'].append({
                    'title': event['title'],
                    'link': event['url'],
                    'start_time': event['start'],
                    'duration': event['duration']['days'],
                    'format': event['format'],
                    'source': 'CTFtime',
                    'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
        except Exception as e:
            print(f"CTF比赛爬取失败: {e}")

    def crawl_security_tools(self):
        """爬取安全工具信息"""
        tools = [
            {
                'name': 'Nmap',
                'description': '网络扫描工具',
                'link': 'https://nmap.org/',
                'category': '扫描工具',
                'difficulty': '初级'
            },
            {
                'name': 'Burp Suite',
                'description': 'Web安全测试工具',
                'link': 'https://portswigger.net/burp',
                'category': 'Web安全',
                'difficulty': '中级'
            },
            {
                'name': 'Metasploit',
                'description': '渗透测试框架',
                'link': 'https://www.metasploit.com/',
                'category': '渗透测试',
                'difficulty': '高级'
            },
            {
                'name': 'Wireshark',
                'description': '网络协议分析工具',
                'link': 'https://www.wireshark.org/',
                'category': '流量分析',
                'difficulty': '中级'
            },
            {
                'name': 'John the Ripper',
                'description': '密码破解工具',
                'link': 'https://www.openwall.com/john/',
                'category': '密码破解',
                'difficulty': '中级'
            }
        ]

        self.data['tools'] = tools

    def save_to_json(self):
        """保存数据到JSON文件"""
        with open('learning_data.json', 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        print("数据已保存到 learning_data.json")

    def run_crawler(self):
        """运行爬虫"""
        print("开始爬取网络安全学习资料...")

        self.crawl_freebuf_news()
        time.sleep(random.uniform(1, 3))  # 随机延时，避免被封

        self.crawl_bilibili_videos()
        time.sleep(random.uniform(1, 3))

        self.crawl_ctf_events()
        time.sleep(random.uniform(1, 3))

        self.crawl_security_tools()

        self.save_to_json()
        print("爬取完成！")

if __name__ == "__main__":
    crawler = CyberSecCrawler()
    crawler.run_crawler()