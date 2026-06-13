from flask import Flask, render_template, redirect
import sqlite3
import requests

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    """)

    conn.commit()
    conn.close()

def get_random_quote():
    try:
        url = "https://api.quotable.io/random"
        response = requests.get(url, timeout=5)
        data = response.json()

        quote = data["content"]
        author = data["author"]

    except:
        quote = "The only way to do great work is to love what you do."
        author = "Steve Jobs"

    return quote, author

@app.route("/")
def home():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM history ORDER BY id DESC")
    history = cursor.fetchall()

    conn.close()

    return render_template("index.html", quote=None, author=None, history=history)

@app.route("/generate")
def generate():
    quote, author = get_random_quote()

    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO history (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()

    cursor.execute("SELECT * FROM history ORDER BY id DESC")
    history = cursor.fetchall()

    conn.close()

    return render_template("index.html", quote=quote, author=author, history=history)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)