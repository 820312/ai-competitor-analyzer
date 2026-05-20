# AI 竞品功能对比分析器
一个基于DeepSeek的竞品功能对比分析工具。输入两个产品的功能描述，自动输出结构化Markdown对比表格，标注功能差异类型，并附上总结
## 项目启动
1. 使用Python
3. 在`.env`文件中配置DeepSeek API Key
4. 启动应用`python app.py`
5. 浏览器访问`http://127.0.0.1:5000`
## 技术栈
- Python Flask
- DeepSeek API
- 原生HTML/CSS
## 项目结构
| 文件 | 说明 |
|:---|:---|
| app.py | 主应用，路由 /compare |
| prompt.py | Prompt 模板，独立维护 |
| templates/index.html | 前端页面 |
| requirements.txt | Python 依赖 |
| .env | API Key |
## 使用示例
1. 打开页面，在textarea中粘贴产品A和产品B的功能介绍
2. 点击“开始对比”。
3. 等待5-10秒，页面展示Markdown对比表格和总结
## 测试样例
见`tests/`目录下的输入输出截图
## 演示视频
见`demo/`目录下的录屏文件
## AI 协作说明
本项目采用AI辅助开发，详见[AI_COLLABORATION.md]
## 排错记录
详见[DEBUG_LOG.md]