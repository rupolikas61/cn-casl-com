import json
import datetime

SITE_DATA = {
    "url": "https://cn-casl.com",
    "keywords": ["中国体育彩票", "公益彩票", "体彩", "彩票信息"],
    "tags": ["体育", "公益", "彩票"],
    "description": "中国体育彩票官方信息发布平台，提供权威的体彩资讯、开奖公告和公益动态。"
}

def format_keywords(kw_list: list) -> str:
    """将关键词列表格式化为带分隔符的字符串"""
    return " | ".join(kw_list)

def format_tags(tag_list: list) -> str:
    """将标签列表格式化为带前缀的字符串"""
    return ", ".join(f"#{tag}" for tag in tag_list)

def build_summary_block(data: dict) -> dict:
    """构建结构化摘要块"""
    return {
        "site_url": data["url"],
        "keywords": format_keywords(data["keywords"]),
        "tags": format_tags(data["tags"]),
        "description": data["description"].strip(),
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    }

def render_json(summary: dict) -> str:
    """将摘要渲染为格式化JSON字符串"""
    return json.dumps(summary, ensure_ascii=False, indent=2)

def render_text(summary: dict) -> str:
    """将摘要渲染为纯文本报告"""
    lines = [
        "=" * 50,
        "站点摘要报告",
        "=" * 50,
        f"URL:         {summary['site_url']}",
        f"关键词:      {summary['keywords']}",
        f"标签:        {summary['tags']}",
        f"说明:        {summary['description']}",
        f"生成时间:    {summary['generated_at']}",
        "=" * 50
    ]
    return "\n".join(lines)

def render_html(summary: dict) -> str:
    """将摘要渲染为简单HTML片段（不包含外部资源）"""
    html_parts = [
        "<div class='site-summary'>",
        f"  <h2>站点摘要</h2>",
        f"  <p><strong>URL:</strong> <a href='{summary['site_url']}'>{summary['site_url']}</a></p>",
        f"  <p><strong>关键词:</strong> {summary['keywords']}</p>",
        f"  <p><strong>标签:</strong> {summary['tags']}</p>",
        f"  <p><strong>说明:</strong> {summary['description']}</p>",
        f"  <p><em>生成时间: {summary['generated_at']}</em></p>",
        "</div>"
    ]
    return "\n".join(html_parts)

def main():
    # 使用内置站点资料构建摘要
    summary = build_summary_block(SITE_DATA)

    # 输出三种格式的摘要
    print("=== JSON 格式 ===")
    print(render_json(summary))

    print("\n=== 纯文本格式 ===")
    print(render_text(summary))

    print("\n=== HTML 格式 ===")
    print(render_html(summary))

    # 简单验证：确保所有必要字段非空
    required_fields = ["site_url", "keywords", "tags", "description", "generated_at"]
    for field in required_fields:
        if not summary.get(field):
            print(f"警告：字段 '{field}' 为空")

    # 统计字符长度（仅供调试）
    total_length = sum(len(str(v)) for v in summary.values())
    print(f"\n摘要总字符长度: {total_length}")

if __name__ == "__main__":
    main()