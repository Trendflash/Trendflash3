import os
import json
from datetime import datetime

# OpenAI API利用の場合
try:
    from openai import OpenAI
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
except ImportError:
    client = None
    print("OpenAIモジュールがありません。サンプル記事を生成します。")

JSON_FILE = "articles.json"

def create_article():
    # 既存の記事読み込み
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            articles = json.load(f)
    else:
        articles = []

    # 新しい記事生成
    if client:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "TrendFlash用の記事を1件生成してください"}]
        )
        content = response.choices[0].message.content
    else:
        content = "これはサンプル記事です。自動更新テスト用。"

    articles.append({
        "title": f"新記事 {len(articles)+1}",
        "content": content,
        "date": datetime.now().isoformat()
    })

    # JSON 保存
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)

    # HTML 生成（連番を既存記事数+1 にする）
    html_filename = f"article{len(articles)}.html"
    with open(html_filename, "w", encoding="utf-8") as f:
        f.write(f"<html><body><h1>{articles[-1]['title']}</h1><p>{content}</p></body></html>")

    print(f"{html_filename} を生成しました。")

if __name__ == "__main__":
    create_article()