import json
from datetime import datetime

class WebsiteUpdater:
    def __init__(self):
        self.html_file = 'index.html'
        self.data_file = 'learning_data.json'

    def load_data(self):
        """加载爬虫数据"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("未找到数据文件，请先运行爬虫")
            return None

    def update_news_section(self, data):
        """更新新闻区域"""
        news_html = ""
        for news in data['news'][:3]:  # 只显示最新的3条
            news_html += f"""
            <div class="news-item">
                <h4><a href="{news['link']}" target="_blank">{news['title']}</a></h4>
                <p class="news-summary">{news['summary'][:100]}...</p>
                <small>来源: {news['source']} | 爬取时间: {news['crawl_time']}</small>
            </div>
            """

        return news_html

    def update_tutorials_section(self, data):
        """更新教程区域"""
        tutorials_html = ""
        for tutorial in data['tutorials'][:3]:  # 只显示最新的3个
            tutorials_html += f"""
            <div class="tutorial-item">
                <h4><a href="{tutorial['link']}" target="_blank">{tutorial['title']}</a></h4>
                <p>UP主: {tutorial['author']} | 时长: {tutorial['duration']} | 播放量: {tutorial['views']}</p>
                <small>爬取时间: {tutorial['crawl_time']}</small>
            </div>
            """

        return tutorials_html

    def update_tools_section(self, data):
        """更新工具区域"""
        tools_html = ""
        for tool in data['tools']:
            tools_html += f"""
            <div class="tool-item">
                <h4>{tool['name']}</h4>
                <p>{tool['description']}</p>
                <p>分类: {tool['category']} | 难度: {tool['difficulty']}</p>
                <a href="{tool['link']}" target="_blank" class="tool-link">访问官网</a>
            </div>
            """

        return tools_html

    def update_ctf_section(self, data):
        """更新CTF比赛区域"""
        ctf_html = ""
        for event in data['ctf_events']:
            ctf_html += f"""
            <div class="ctf-item">
                <h4><a href="{event['link']}" target="_blank">{event['title']}</a></h4>
                <p>开始时间: {event['start_time']}</p>
                <p>持续时间: {event['duration']} 天 | 形式: {event['format']}</p>
                <small>信息来源: {event['source']}</small>
            </div>
            """

        return ctf_html

    def update_website(self):
        """更新网站内容"""
        data = self.load_data()
        if not data:
            return

        # 读取当前HTML文件
        with open(self.html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()

        # 更新各个区域
        news_section = self.update_news_section(data)
        tutorials_section = self.update_tutorials_section(data)
        tools_section = self.update_tools_section(data)
        ctf_section = self.update_ctf_section(data)

        # 替换占位符
        html_content = html_content.replace('<!-- NEWS_PLACEHOLDER -->', news_section)
        html_content = html_content.replace('<!-- TUTORIALS_PLACEHOLDER -->', tutorials_section)
        html_content = html_content.replace('<!-- TOOLS_PLACEHOLDER -->', tools_section)
        html_content = html_content.replace('<!-- CTF_PLACEHOLDER -->', ctf_section)

        # 添加更新时间
        update_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        html_content = html_content.replace('<!-- LAST_UPDATE -->', update_time)

        # 写回文件
        with open(self.html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)

        print(f"网站已更新！最后更新时间: {update_time}")

if __name__ == "__main__":
    updater = WebsiteUpdater()
    updater.update_website()