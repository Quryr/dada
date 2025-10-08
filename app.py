
import os
from flask import Flask, render_template, send_from_directory, jsonify, request

app = Flask(__name__, static_folder='static', template_folder='templates')

# Dummy data to mimic the screenshot
CATEGORIES = [
    {"id":"all", "title":"Все"},
    {"id":"free", "title":"Бесплатные Кейсы"},
    {"id":"limited", "title":"Лимитированные кейсы"},
    {"id":"mix", "title":"Микс Кейсы"},
    {"id":"nft", "title":"Только NFT Кейсы"},
    {"id":"allin", "title":"ALL IN Кейсы"},
    {"id":"tickets", "title":"Кейсы за Билеты"},
]

CASES = [
    {"id": 1, "title": "Бесплатный за промокод", "price": 0, "min_topup": 0},
    {"id": 2, "title": "Бесплатный за пополнение от 1000", "price": 0, "min_topup": 1000},
    {"id": 3, "title": "Бесплатный за пополнение от 2000", "price": 0, "min_topup": 2000},
    {"id": 4, "title": "Бесплатный за пополнение от 5000", "price": 0, "min_topup": 5000},
    {"id": 5, "title": "Бесплатный за пополнение от 10000", "price": 0, "min_topup": 10000},
    {"id": 6, "title": "Бесплатный за пополнение от 20000", "price": 0, "min_topup": 20000},
]

@app.route('/')
def index():
    # Optional: read initData from Telegram WebApp (if running inside Telegram)
    return render_template('index.html', categories=CATEGORIES, cases=CASES)

@app.route('/api/categories')
def api_categories():
    return jsonify(CATEGORIES)

@app.route('/api/cases')
def api_cases():
    # simple filter by category if needed; for now all free
    return jsonify(CASES)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=True)
