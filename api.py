import os
import requests
from flask import Flask, jsonify
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWSAPI_KEY")
NEWS_API_URL = "https://newsapi.org/v2/top-headlines"

app = Flask(__name__)

@app.route("/news", methods=["GET"])
def get_news():
    if not NEWS_API_KEY:
        return jsonify({"error": "API key tidak ditemukan"}), 500

    params = {
        "country": "id",
        "pageSize": 10,
        "apiKey": NEWS_API_KEY
    }

    response = requests.get(NEWS_API_URL, params=params)

    if response.status_code != 200:
        return jsonify({
            "error": "Gagal mengambil data berita",
            "status_code": response.status_code
        }), 500

    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True)
