import os
import json
import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# ─── DeepSeek API 配置 ───────────────────────────────────────
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"
DEEPSEEK_MODEL = "deepseek-chat"

# ─── 加载 Prompt 模板 ────────────────────────────────────────
def load_prompt(name):
    path = os.path.join(os.path.dirname(__file__), "prompts", f"{name}.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# ─── 加载热门话题 CSV ────────────────────────────────────────
HOT_TOPICS = []
csv_path = os.path.join(os.path.dirname(__file__), "static", "hot_topics.csv")
if os.path.exists(csv_path):
    import csv
    # 尝试多种编码
    for enc in ["utf-8-sig", "gbk", "gb2312", "utf-8"]:
        try:
            with open(csv_path, "r", encoding=enc) as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    if row and len(row) >= 2:
                        HOT_TOPICS.append({"name": row[0].strip(), "count": row[1].strip()})
            if HOT_TOPICS:
                print(f"✅ 已加载 {len(HOT_TOPICS)} 个热门话题（编码：{enc}）")
                break
        except:
            continue

# ─── 调用 DeepSeek API ───────────────────────────────────────
def call_deepseek(system_prompt, user_message, temperature=0.7):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    payload = {
        "model": DEEPSEEK_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        "temperature": temperature,
        "max_tokens": 2000
    }
    try:
        resp = requests.post(DEEPSEEK_API_URL, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        content = data["choices"][0]["message"]["content"]
        # 尝试解析 JSON
        return try_parse_json(content)
    except Exception as e:
        return {"error": str(e), "raw": content if 'content' in dir() else ""}

def try_parse_json(text):
    """从AI回复中提取JSON"""
    import re
    # 尝试直接解析
    try:
        return json.loads(text)
    except:
        pass
    # 尝试从 ```json ... ``` 中提取
    match = re.search(r'```(?:json)?\s*([\s\S]*?)\s*```', text)
    if match:
        try:
            return json.loads(match.group(1))
        except:
            pass
    # 尝试从 { ... } 中提取
    match = re.search(r'\{[\s\S]*\}', text)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            pass
    return {"raw": text, "error": "无法解析为JSON"}

# ─── 格式化视频数据（新版支持5条视频+评论）──────────────
def format_video_data(videos):
    if not videos:
        return "（未提供视频数据）"
    parts = []
    for i, v in enumerate(videos, 1):
        parts.append(f"--- 视频{i} ---")
        parts.append(f"标题：{v.get('title','')}")
        parts.append(f"简介：{v.get('description','')}")
        parts.append(f"内容概要：{v.get('contentSummary','')}")
        parts.append(f"播放量：{v.get('views','')} | 点赞：{v.get('likes','')} | 评论数：{v.get('comments','')}")
        top_comments = v.get("topComments", [])
        if top_comments:
            parts.append("高赞评论：")
            for j, c in enumerate(top_comments, 1):
                parts.append(f"  {j}. {c.get('text','')}（{c.get('likes','0')}赞）")
    return "\n".join(parts)

# ─── 加载模拟视频分析数据 ──────────────────────────────────
VIDEO_ANALYSIS_DATA = []
csv_data_path = os.path.join(os.path.dirname(__file__), "..", "模拟视频数据_20260506.csv")
csv_data_path2 = os.path.join(os.path.dirname(__file__), "static", "模拟视频数据_20260506.csv")
for p in [csv_data_path, csv_data_path2]:
    if os.path.exists(p):
        csv_data_path = p
        break

if os.path.exists(csv_data_path):
    import csv
    for enc in ["gbk", "gb2312", "utf-8-sig", "utf-8"]:
        try:
            with open(csv_data_path, "r", encoding=enc) as f:
                reader = csv.reader(f)
                rows = list(reader)
            if len(rows) >= 2:
                VIDEO_ANALYSIS_DATA = rows
                print(f"✅ 已加载 {len(rows)-1} 行视频分析数据（编码：{enc}）")
                break
        except:
            continue

def parse_video_analysis_data(rows):
    """将CSV原始数据解析为结构化视频数据"""
    if not rows or len(rows) < 2:
        return []
    
    header = rows[0]  # ['数据分类', '具体指标', '视频1', '对标1', '视频2', '对标2', '视频3', '对标3']
    
    # 提取视频名称
    v1_name = header[2] if len(header) > 2 else "视频1"
    v2_name = header[4] if len(header) > 4 else "视频2"
    v3_name = header[6] if len(header) > 6 else "视频3"
    
    videos = [
        {"id": 1, "name": v1_name.replace("视频 1：", "").replace("视频1：", ""), "col": 2, "benchCol": 3, "博主": "小鹿居家塑形记", "粉丝": "3.8万"},
        {"id": 2, "name": v2_name.replace("视频 2：", "").replace("视频2：", ""), "col": 4, "benchCol": 5, "博主": "罐头的日常小铺", "粉丝": "2.7万"},
        {"id": 3, "name": v3_name.replace("视频 3：", "").replace("视频3：", ""), "col": 6, "benchCol": 7, "博主": "老徐的买车实话", "粉丝": "2.6万"}
    ]
    
    # 解析每行数据
    data_rows = rows[1:]  # 跳过header
    
    for v in videos:
        metrics = []
        for row in data_rows:
            if len(row) < 8:
                continue
            category = row[0].strip()
            metric_name = row[1].strip()
            value = row[v["col"]].strip() if len(row) > v["col"] else ""
            benchmark = row[v["benchCol"]].strip() if len(row) > v["benchCol"] else ""
            metrics.append({
                "category": category,
                "metric": metric_name,
                "value": value,
                "benchmark": benchmark
            })
        v["metrics"] = metrics
    
    # 添加定位信息
    video_details = {
        1: {"定位": "新手友好居家轻健身", "emoji": "🏋️", "color": "emerald"},
        2: {"定位": "低卡减脂早餐食谱分享", "emoji": "🥗", "color": "amber"},
        3: {"定位": "燃油车主视角真实评车", "emoji": "🚗", "color": "blue"}
    }
    for v in videos:
        details = video_details.get(v["id"], {})
        v["positioning"] = details.get("定位", "")
        v["emoji"] = details.get("emoji", "📹")
        v["color"] = details.get("color", "primary")
        
        # 提取关键摘要数据用于卡片展示
        for m in v["metrics"]:
            if "播放量" in m["metric"]:
                v["views"] = m["value"]
            elif "点赞数" in m["metric"] or "点赞率" in m["metric"]:
                v["likes"] = m["value"]
            elif "完播率" in m["metric"]:
                v["completionRate"] = m["value"]
            elif "3 秒" in m["metric"]:
                v["retention3s"] = m["value"]
            elif "转发" in m["metric"]:
                v["shares"] = m["value"]
            elif "评论" in m["metric"] and "关键词" not in m["metric"]:
                v["comments"] = m["value"]
            elif "视频时长" in m["metric"]:
                v["duration"] = m["value"]
            elif "新增关注" in m["metric"]:
                v["newFollowers"] = m["value"]
    
    return videos

ANALYSIS_VIDEOS = parse_video_analysis_data(VIDEO_ANALYSIS_DATA)

def format_video_for_prompt(video):
    """将结构化视频数据格式化为Prompt中的文本"""
    lines = [f"视频名称：{video['name']}"]
    lines.append(f"博主账号：{video['博主']}")
    lines.append(f"粉丝量级：{video['粉丝']}")
    lines.append(f"视频定位：{video['positioning']}")
    lines.append("")
    lines.append("=== 详细数据 ===")
    
    current_cat = ""
    for m in video["metrics"]:
        if m["category"] != current_cat:
            current_cat = m["category"]
            lines.append(f"\n【{current_cat}】")
        bench = f"（同赛道均值：{m['benchmark']}）" if m["benchmark"] and m["benchmark"] != "-" else ""
        lines.append(f"  {m['metric']}：{m['value']}{bench}")
    
    return "\n".join(lines)

# ─── 路由 ────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/diagnose")
def diagnose():
    return render_template("diagnose.html")

@app.route("/ideas")
def ideas():
    return render_template("ideas.html")

@app.route("/strategy")
def strategy():
    return render_template("strategy.html")

# ─── API: 内容诊断 ───────────────────────────────────────────
@app.route("/api/diagnose", methods=["POST"])
def api_diagnose():
    data = request.json
    account_name = data.get("accountName", "")
    followers = data.get("followers", "")
    bio = data.get("bio", "")
    total_likes = data.get("totalLikes", "")
    total_favorites = data.get("totalFavorites", "")
    category = data.get("category", "")
    audience = data.get("audience", "")
    strengths = data.get("strengths", "")
    videos = data.get("videos", [])

    video_data_str = format_video_data(videos)

    prompt_template = load_prompt("diagnose")
    system_prompt = prompt_template.format(
        accountName=account_name,
        followers=followers,
        bio=bio,
        totalLikes=total_likes,
        totalFavorites=total_favorites,
        category=category,
        audience=audience,
        strengths=strengths,
        videoData=video_data_str
    )

    user_msg = f"请帮我分析以下KOC的内容定位：\n账号：{account_name}\n领域：{category}\n粉丝：{followers}\n请给出专业诊断。"

    result = call_deepseek(system_prompt, user_msg)
    return jsonify(result)

# ─── API: 选题生成（含热门话题参考）────────────────────────
@app.route("/api/ideas", methods=["POST"])
def api_ideas():
    data = request.json
    positioning = data.get("positioning", "")
    category = data.get("category", "")
    audience = data.get("audience", "")
    tags = data.get("tags", "")
    video_performance = data.get("videoPerformance", "")
    count = data.get("count", 5)

    # 获取热门话题列表
    hot_topics_str = "\n".join([f"- {t['name']}（{t['count']}）" for t in HOT_TOPICS]) if HOT_TOPICS else "暂无热门话题数据"

    prompt_template = load_prompt("ideas")
    system_prompt = prompt_template.format(
        positioning=positioning,
        category=category,
        audience=audience,
        tags=tags,
        videoPerformance=video_performance,
        count=count,
        hotTopics=hot_topics_str
    )

    user_msg = f"基于以下KOC信息生成{count}个选题：\n定位：{positioning}\n领域：{category}"

    result = call_deepseek(system_prompt, user_msg, temperature=0.8)
    return jsonify(result)

# ─── API: 发布策略 ───────────────────────────────────────────
@app.route("/api/strategy", methods=["POST"])
def api_strategy():
    data = request.json
    topic = data.get("topic", "")
    content_type = data.get("contentType", "短视频")
    audience = data.get("audience", "")
    category = data.get("category", "")
    tags = data.get("tags", "")
    video_data = data.get("videoData", "")

    prompt_template = load_prompt("strategy")
    system_prompt = prompt_template.format(
        topic=topic,
        contentType=content_type,
        audience=audience,
        category=category,
        tags=tags,
        videoData=video_data
    )

    user_msg = f"请为以下内容优化发布策略：\n主题：{topic}\n类型：{content_type}\n领域：{category}"

    result = call_deepseek(system_prompt, user_msg)
    return jsonify(result)

# ─── 路由: 运营助手 ─────────────────────────────────────────
@app.route("/operation")
def operation():
    return render_template("operation.html")

# ─── API: 运营助手 ───────────────────────────────────────────
@app.route("/api/operation", methods=["POST"])
def api_operation():
    data = request.json
    mode = data.get("mode", "public")  # "public" or "private"
    topic = data.get("topic", "")
    content_type = data.get("contentType", "短视频")
    category = data.get("category", "")
    audience = data.get("audience", "")
    tags = data.get("tags", "")
    video_performance = data.get("videoPerformance", "")

    prompt_template = load_prompt("operation")
    system_prompt = prompt_template.format(
        mode=mode,
        topic=topic,
        contentType=content_type,
        category=category,
        audience=audience,
        tags=tags,
        videoPerformance=video_performance
    )

    user_msg = f"请为以下内容生成运营助手内容：\n主题：{topic}\n领域：{category}\n模式：{'公域运营' if mode=='public' else '私域运营'}"
    
    result = call_deepseek(system_prompt, user_msg, temperature=0.7)
    return jsonify(result)

# ─── 路由: 轻量化数据分析 ──────────────────────────────────
@app.route("/analysis")
def analysis():
    return render_template("analysis.html")

# ─── API: 获取模拟视频数据 ──────────────────────────────────
@app.route("/api/video-data")
def api_video_data():
    videos = []
    for v in ANALYSIS_VIDEOS:
        videos.append({
            "id": v["id"],
            "name": v["name"],
            "博主": v["博主"],
            "粉丝": v["粉丝"],
            "positioning": v["positioning"],
            "emoji": v["emoji"],
            "color": v["color"],
            "views": v.get("views", ""),
            "likes": v.get("likes", ""),
            "completionRate": v.get("completionRate", ""),
            "retention3s": v.get("retention3s", ""),
            "shares": v.get("shares", ""),
            "comments": v.get("comments", ""),
            "duration": v.get("duration", ""),
            "newFollowers": v.get("newFollowers", "")
        })
    return jsonify({"videos": videos})

# ─── API: 分析视频数据 ──────────────────────────────────────
@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.json
    video_id = data.get("videoId")
    
    video = None
    for v in ANALYSIS_VIDEOS:
        if v["id"] == video_id:
            video = v
            break
    
    if not video:
        return jsonify({"error": "未找到该视频数据"})
    
    video_data_str = format_video_for_prompt(video)
    
    prompt_template = load_prompt("analysis")
    system_prompt = prompt_template + "\n\n" + video_data_str
    
    user_msg = f"请帮我分析这条视频的数据：{video['name']}（博主：{video['博主']}，定位：{video['positioning']}）"
    
    result = call_deepseek(system_prompt, user_msg, temperature=0.5)
    
    # 补充视频基本信息到结果中
    if "error" not in result:
        result["videoName"] = video["name"]
        result["videoPositioning"] = video["positioning"]
        result["博主"] = video["博主"]
    
    return jsonify(result)

# ─── API: 热门话题 ───────────────────────────────────────────
@app.route("/api/hot-topics")
def api_hot_topics():
    return jsonify({"topics": HOT_TOPICS, "total": len(HOT_TOPICS), "date": "2026-05-05"})

# ─── API: 健康检查 ───────────────────────────────────────────
@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "model": DEEPSEEK_MODEL})

# ─── 启动 ────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
