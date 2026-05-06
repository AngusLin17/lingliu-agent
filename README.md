# 灵流·视频号创作者Agent 🤖

> **腾讯PCG「AI+社媒流量密码」比赛作品**
>
> 专为微信视频号普通KOC打造的全能AI助手——内容诊断、选题生成、发布策略优化、运营助手、轻量化数据分析，一站式闭环提升账号流量与粉丝增长。

---

## 项目简介

**目标用户**：视频号普通KOC（5千-5万粉丝），没有专业运营团队，靠自己摸索内容创作

**核心价值**：
- 🔍 **内容诊断** — AI分析账号定位与内容表现，找出优势与改进方向
- 💡 **选题生成** — 结合视频号官方热门话题，自动生成高潜力选题
- 🎯 **发布策略** — 推荐最佳发布时间、标题优化与互动话术
- 💬 **运营助手** — 公域互动提效 + 微信私域生态联动
- 📊 **数据分析** — 视频数据可视化解读，给出可直接落地的改进建议

**技术特色**：
- 功能间**数据自动联动**（诊断→选题→策略→运营自动填充参数）
- **极简交互**设计（少输入、多选择），降低使用门槛
- 内置 **3位模拟博主案例**，一键体验全流程

---

## 快速启动

### 环境要求

- Python 3.8+
- Windows / macOS / Linux

### 第一步：获取 API Key

1. 前往 [DeepSeek 开放平台](https://platform.deepseek.com/) 注册账号
2. 在控制台中创建 API Key 并复制

### 第二步：启动项目

**Windows 用户（推荐）**：
双击 `start.bat`，按提示操作即可。

**手动启动（所有平台）**：

```bash
# 1. 进入项目目录
cd 灵流-视频号创作者Agent

# 2. 复制环境变量模板
cp .env.example .env        # macOS / Linux
copy .env.example .env      # Windows

# 3. 编辑 .env 文件，填入你的 DeepSeek API Key
#    DEEPSEEK_API_KEY=sk-你的密钥

# 4. 安装依赖
pip install -r requirements.txt

# 5. 启动服务
python app.py

# 6. 打开浏览器访问
#    http://localhost:5000
```

---

## 功能使用指南

### 1️⃣ 内容方向诊断
- 填写账号信息与已发布视频数据
- AI分析现有内容表现，找出优势与不足
- 明确最适合你的内容定位

### 2️⃣ 选题内容生成
- 基于内容定位，AI自动生成高潜力选题
- 附带内容大纲和开头钩子
- 参考视频号官方热门话题（内置51个话题）

### 3️⃣ 发布策略优化
- AI推荐最佳发布时间
- 标题优化建议 + 一键复制
- 推荐标签 + 互动引导话术
- 数据自动联动：选题页选择后自动带入

### 4️⃣ 运营助手
- 公域模式：预判评论问题、生成回复模板
- 私域模式：朋友圈文案、社群转发话术、私域冷启动策略

### 5️⃣ 轻量化数据分析
- 模拟授权 → 选择视频 → AI深度分析
- **可视化图表**：雷达图（留存对比）+ 柱状图（互动率对比）
- **白话解读**：每个指标用通俗语言解释含义
- **可落地建议**：最需要改善的操作步骤 + 快速见效技巧

---

## 项目结构

```
灵流-视频号创作者Agent/
├── app.py                      # Flask主程序（后端）
├── requirements.txt            # Python依赖
├── .env.example                # API密钥模板
├── start.bat                   # Windows一键启动脚本
├── README.md                   # 本文档
├── prompts/                    # AI提示词模板
│   ├── diagnose.txt            # 内容诊断
│   ├── ideas.txt               # 选题生成
│   ├── strategy.txt            # 发布策略
│   ├── operation.txt           # 运营助手
│   └── analysis.txt            # 数据分析
├── static/                     # 静态资源
│   ├── css/style.css           # 样式文件
│   ├── logo-icon.png           # 品牌图标
│   ├── logo-text.png           # 品牌文字Logo
│   ├── wenzi.png               # 品牌艺术字
│   ├── hot_topics.csv          # 视频号官方热门话题
│   └── 模拟视频数据_20260506.csv # 模拟数据分析数据
└── templates/                  # HTML模板
    ├── index.html              # 首页
    ├── diagnose.html           # 内容诊断
    ├── ideas.html              # 选题生成
    ├── strategy.html           # 发布策略
    ├── operation.html          # 运营助手
    └── analysis.html           # 数据分析
```

---

## 技术栈

| 类别 | 技术 |
|------|------|
| 后端框架 | Python Flask |
| AI模型 | DeepSeek API (deepseek-chat) |
| 前端 | TailwindCSS（CDN） |
| 数据可视化 | Chart.js（CDN） |
| 数据存储 | LocalStorage（浏览器端） |
| 部署 | 本地运行（Python） |

---

## 参赛说明

- **队伍信息**：香港中文大学（深圳）市场营销硕士
- **选题方向**：AI+社媒流量密码
- **测试账号**：内置3位KOC模拟数据，无需真实账号即可体验完整功能
- **数据说明**：视频数据由AI模拟生成，仅用于功能演示

---

## 部署上线（Zeabur 推荐 ⭐）

一键部署到云端，关电脑也能访问，国内访问速度快。

### 三步部署

**第一步：上传代码到 GitHub**

```bash
# 1. 在你电脑上创建 GitHub 仓库
# 2. 在项目目录执行：
git init
git add .
git commit -m "init"
git remote add origin https://github.com/你的用户名/灵流-视频号创作者Agent.git
git push -u origin main
```

**第二步：在 Zeabur 部署**

1. 打开 [zeabur.com](https://zeabur.com)，用 GitHub 登录
2. 点击 **「Create Project」→「Deploy from GitHub」**
3. 选择刚才上传的仓库
4. Zeabur 自动检测 Python，部署开始

**第三步：配置环境变量**

1. 部署完成后，进入项目 **「Variables」** 页面
2. 添加一个变量：
   - **Key**: `DEEPSEEK_API_KEY`
   - **Value**: 你的 DeepSeek API Key
3. 等待自动重新部署（约1分钟）

### 完成

部署成功后你会获得一个链接：
```
https://你的项目名.zeabur.app
```

把这个链接发给任何人，他们都可以直接使用！

> ⚠️ 记得把 `.env` 文件中的 `FLASK_ENV=development` 去掉或改为 `production`，Zeabur 上通过环境变量设置即可。

---

## 常见问题

**Q：启动后页面显示异常？**
确保使用最新版 Chrome / Edge 浏览器。

**Q：AI分析返回空结果？**
检查 `.env` 文件中 `DEEPSEEK_API_KEY` 是否正确，以及网络是否能访问 DeepSeek API。

**Q：如何修改模拟数据？**
编辑 `static/模拟视频数据_20260506.csv` 即可更新分析页面的视频数据。

---

*灵流 · 让每个创作者都拥有AI增长顾问*
