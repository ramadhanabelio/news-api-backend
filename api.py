import os
import requests
from dotenv import load_dotenv
from flask import request, Flask, jsonify

load_dotenv()

NEWS_API_KEY = os.getenv("NEWSAPI_KEY")
NEWS_API_URL = "https://newsapi.org/v2/everything"

CATEGORY_KEYWORDS = {
    "technology": "teknologi OR AI OR startup OR digital",
    "business": "bisnis OR ekonomi OR startup",
    "sports": "olahraga OR sepakbola OR basket",
    "health": "kesehatan OR medis",
    "education": "pendidikan OR sekolah OR universitas",
    "politics": "politik OR pemerintahan"
}

app = Flask(__name__)

@app.route("/news", methods=["GET"])
def get_news():
    if not NEWS_API_KEY:
        return jsonify({"error": "API key tidak ditemukan"}), 500

    category = request.args.get("category")
    if category:
        category = category.lower()
    q = request.args.get("q")

    if category in CATEGORY_KEYWORDS:
        query = CATEGORY_KEYWORDS[category]
    elif q:
        query = q
    else:
        query = "berita"

    page_size = min(int(request.args.get("pageSize", 10)), 30)
    source = request.args.get("source")

    params = {
        "q": query,
        "language": "id",
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "page": 1,
        "apiKey": NEWS_API_KEY
    }

    try:
        response = requests.get(NEWS_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        return jsonify({
            "error": "Gagal mengambil data berita",
            "detail": str(e)
        }), 500

    articles = []
    for article in data.get("articles", []):
        if source and article.get("source", {}).get("name") != source:
            continue

        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "url": article.get("url"),
            "publishedAt": article.get("publishedAt"),
            "source": article.get("source", {}).get("name")
        })

    return jsonify({
        "status": "ok",
        "category": category,
        "query_used": query,
        "totalResults": len(articles),
        "articles": articles
    })

if __name__ == "__main__":
    app.run(debug=True)
