# AI 协作说明
## 使用工具
- Claude Code：命令行交互
- VS Code：代码编辑与调试
## 协作过程
### 1. 项目骨架生成
需求描述：一个Flask Web应用，接收两个产品的功能描述，调用DeepSeek进行对比分析，输出结构化Markdown表格
Claude Code生成：app.py完整代码、templates/index.html前端页面、prompt.py模板文件、requirements.txt
### 2. Prompt设计
由我独立完成。设计要点：
- 约束输出为Markdown表格，列包含功能维度、A表现、B表现、差异类型
- 差异类型限定为“新增/增强/缺失/一致”四类，减少模型自由发挥
- 要求表格至少包含5个功能维度，确保输出完整
- temperature设为0.1，确保输出稳定
### 3. 调试与修改
- 问题1：模型返回的Markdown偶尔被 ``` 包裹，导致前端渲染异常。向Claude Code描述现象后，获得正则剥离方案
- 问题2：输入为空时后端报错。我要求Claude Code添加前端必填验证和后端非空判断
### 4. 我的角色
- 产品决策：定义用户、场景、MVP范围
- Prompt设计：独立编写并调优
- 测试验证：准备测试用例，判断输出质量
- 排错判断：定位问题并描述给Claude Code
### 5. Claude Code 的角色
- 代码生成：Flask骨架、HTML/CSS、正则表达式
- 快速修复：根据我的描述修改特定代码段
- 模板化：将Prompt抽取为独立模块