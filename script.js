// 网络安全学习平台交互脚本

document.addEventListener('DOMContentLoaded', function() {
    // 平滑滚动
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // CTA按钮点击事件
    const ctaButton = document.querySelector('.cta-button');
    ctaButton.addEventListener('click', function() {
        alert('欢迎来到网络安全学习之旅！\n\n建议学习顺序：\n1. 先完成第1周的课程\n2. 然后在实验中练习\n3. 最后参与社区讨论\n\n记住：每天坚持1小时，30天后你会感谢现在的自己！');
    });

    // 课程按钮点击事件
    const courseButtons = document.querySelectorAll('.course-btn');
    courseButtons.forEach((button, index) => {
        button.addEventListener('click', function() {
            const courses = [
                {
                    title: '第1周：认识网络安全',
                    content: '学习内容：\n• 网络安全基础概念\n• Kali Linux系统使用\n• nmap网络扫描\n• Burp Suite入门\n\n推荐资源：\n• B站搜索"网络安全入门"\n• 实验吧基础实验\n• FreeBuf技术文章'
                },
                {
                    title: '第2周：Web安全基础',
                    content: '学习内容：\n• SQL注入原理与实战\n• XSS跨站脚本攻击\n• CSRF跨站请求伪造\n• DVWA漏洞练习\n\n推荐资源：\n• PortSwigger Web安全学院\n• OWASP Top 10\n• DVWA靶场练习'
                },
                {
                    title: '第3周：实战演练',
                    content: '学习内容：\n• CTF比赛入门\n• 密码破解技术\n• 权限提升方法\n• 后渗透技术\n\n推荐资源：\n• Hack The Box\n• TryHackMe\n• CTFtime比赛平台'
                }
            ];

            alert(courses[index].title + '\n\n' + courses[index].content);
        });
    });

    // 实验按钮点击事件
    const labButtons = document.querySelectorAll('.lab-btn');
    labButtons.forEach((button, index) => {
        button.addEventListener('click', function() {
            const labs = [
                '端口扫描实验\n\n在这个实验中，你将学习：\n• 使用nmap扫描目标主机\n• 识别开放端口和服务\n• 分析扫描结果\n• 编写扫描脚本\n\n实验环境：Kali Linux虚拟机',
                'SQL注入实验\n\n在这个实验中，你将学习：\n• 识别SQL注入点\n• 使用Burp Suite抓包\n• 构造注入payload\n• 提取数据库信息\n\n实验环境：DVWA靶场',
                'XSS攻击实验\n\n在这个实验中，你将学习：\n• 反射型XSS\n• 存储型XSS\n• DOM型XSS\n• XSS防御方法\n\n实验环境：WebGoat靶场'
            ];

            alert(labs[index]);
        });
    });

    // 添加学习进度跟踪
    let studyProgress = {
        week1: false,
        week2: false,
        week3: false
    };

    // 检查学习进度
    function checkProgress() {
        const completedWeeks = Object.values(studyProgress).filter(Boolean).length;
        const totalWeeks = Object.values(studyProgress).length;

        if (completedWeeks === totalWeeks) {
            alert('🎉 恭喜你完成了30天的网络安全学习计划！\n\n你已经掌握了：\n• 网络安全基础知识\n• Web安全核心技能\n• 渗透测试基本方法\n\n下一步建议：\n• 参加CTF比赛\n• 考取相关认证\n• 深入学习特定方向');
        }
    }

    // 添加键盘快捷键
    document.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === '1') {
            document.getElementById('home').scrollIntoView({ behavior: 'smooth' });
        } else if (e.ctrlKey && e.key === '2') {
            document.getElementById('courses').scrollIntoView({ behavior: 'smooth' });
        } else if (e.ctrlKey && e.key === '3') {
            document.getElementById('labs').scrollIntoView({ behavior: 'smooth' });
        } else if (e.ctrlKey && e.key === '4') {
            document.getElementById('community').scrollIntoView({ behavior: 'smooth' });
        }
    });

    // 添加页面加载动画
    document.body.style.opacity = '0';
    document.body.style.transition = 'opacity 0.5s ease-in-out';

    setTimeout(() => {
        document.body.style.opacity = '1';
    }, 100);

    console.log('网络安全学习平台已加载完成！');
    console.log('快捷键：Ctrl+1 首页, Ctrl+2 课程, Ctrl+3 实验, Ctrl+4 社区');
});

// 手动运行爬虫
function runCrawler() {
    if (confirm('确定要手动更新数据吗？这可能需要几分钟时间。')) {
        alert('正在后台更新数据，请稍候刷新页面查看最新内容...');

        // 这里可以调用Python脚本
        // 实际部署时需要配置服务器端支持
        console.log('爬虫更新功能需要在服务器端配置');
    }
}

// 动态加载数据
function loadDynamicData() {
    fetch('learning_data.json')
        .then(response => response.json())
        .then(data => {
            updateNewsSection(data.news);
            updateTutorialsSection(data.tutorials);
            updateToolsSection(data.tools);
            updateCTFSection(data.ctf_events);
        })
        .catch(error => {
            console.log('数据加载失败，使用默认内容');
        });
}

function updateNewsSection(news) {
    const newsSection = document.getElementById('news-section');
    if (news.length === 0) return;

    let html = '';
    news.slice(0, 3).forEach(item => {
        html += `
            <div class="news-item">
                <h4><a href="${item.link}" target="_blank">${item.title}</a></h4>
                <p class="news-summary">${item.summary.substring(0, 100)}...</p>
                <small>来源: ${item.source} | ${item.crawl_time}</small>
            </div>
        `;
    });

    newsSection.innerHTML = html;
}

function updateTutorialsSection(tutorials) {
    const tutorialsSection = document.getElementById('tutorials-section');
    if (tutorials.length === 0) return;

    let html = '';
    tutorials.slice(0, 3).forEach(item => {
        html += `
            <div class="tutorial-item">
                <h4><a href="${item.link}" target="_blank">${item.title}</a></h4>
                <p>UP主: ${item.author} | 时长: ${item.duration}</p>
                <small>${item.crawl_time}</small>
            </div>
        `;
    });

    tutorialsSection.innerHTML = html;
}

function updateToolsSection(tools) {
    const toolsSection = document.getElementById('tools-section');
    if (tools.length === 0) return;

    let html = '';
    tools.forEach(tool => {
        html += `
            <div class="tool-item">
                <h4>${tool.name}</h4>
                <p>${tool.description}</p>
                <p>分类: ${tool.category} | 难度: ${tool.difficulty}</p>
                <a href="${tool.link}" target="_blank" class="tool-link">访问官网</a>
            </div>
        `;
    });

    toolsSection.innerHTML = html;
}

function updateCTFSection(ctfEvents) {
    const ctfSection = document.getElementById('ctf-section');
    if (ctfEvents.length === 0) return;

    let html = '';
    ctfEvents.forEach(event => {
        html += `
            <div class="ctf-item">
                <h4><a href="${event.link}" target="_blank">${event.title}</a></h4>
                <p>开始时间: ${event.start_time}</p>
                <p>持续时间: ${event.duration} 天</p>
                <small>信息来源: ${event.source}</small>
            </div>
        `;
    });

    ctfSection.innerHTML = html;
}

// 页面加载完成后尝试加载动态数据
document.addEventListener('DOMContentLoaded', function() {
    // ... 之前的代码 ...

    // 尝试加载动态数据
    loadDynamicData();
});

// 添加一些实用的学习工具函数
function generateStudyPlan() {
    const studyPlan = {
        daily: [
            '复习前一天内容（15分钟）',
            '学习新知识（30分钟）',
            '动手实践（15分钟）'
        ],
        weekly: [
            '周一：理论学习',
            '周二：工具使用',
            '周三：实验练习',
            '周四：实战演练',
            '周五：总结复习',
            '周末：自由学习'
        ]
    };

    return studyPlan;
}

function getMotivationalQuote() {
    const quotes = [
        '每一个黑客都是从一个Hello World开始的',
        '网络安全不是终点，而是起点',
        '今天的努力，是为了明天不被黑',
        '学习网络安全，保护数字世界',
        '每一个漏洞都是学习的机会'
    ];

    return quotes[Math.floor(Math.random() * quotes.length)];
}

// 每隔一段时间显示鼓励信息
setInterval(() => {
    if (Math.random() < 0.1) { // 10%的概率
        console.log('%c' + getMotivationalQuote(), 'color: #667eea; font-size: 14px; font-weight: bold;');
    }
}, 30000); // 每30秒检查一次