
from flask import Flask, render_template, request, redirect
import sqlite3
from vision.detect_items import detect_items
from database.db import init_db, add_sale, get_sales

app = Flask(__name__)
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/detect")
def detect():
    items = detect_items()
    total = sum(item['price'] for item in items)

    for item in items:
        add_sale(item['name'], item['price'])

    return render_template("result.html", items=items, total=total)

@app.route("/history")
def history():
    sales = get_sales()
    return render_template("history.html", sales=sales)

if __name__ == "__main__":
    app.run(debug=True)
