"""ЛБ2: простий веб-сервер на Flask (порт 8000)."""
import sqlite3
from datetime import date, datetime, timedelta

import requests
from flask import Flask, Response, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False  # кирилиця у JSON виводиться як є

NBU_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
STATIC_RATE = 41.5  # статичний курс для завдання 3
TEXT_FILE = "messages.txt"
DB_FILE = "messages.db"


# ---------- допоміжні функції ----------

def get_usd_rate(day):
    """Запитує курс USD на дату у НБУ."""
    params = {"valcode": "USD", "date": day.strftime("%Y%m%d"), "json": ""}
    response = requests.get(NBU_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()[0]["rate"]


def format_rate(currency, rate, day):
    """Формує відповідь залежно від заголовка Content-Type запиту."""
    content_type = request.headers.get("Content-Type", "")

    if "application/json" in content_type:
        return jsonify({"currency": currency, "rate": rate, "date": day})

    if "application/xml" in content_type:
        xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f"<rate><currency>{currency}</currency>"
            f"<value>{rate}</value><date>{day}</date></rate>"
        )
        return Response(xml, mimetype="application/xml")

    # заголовка немає - звичайний текст, як у прикладі "USD - 41,5"
    text = f"{currency} - {str(rate).replace('.', ',')}"
    return Response(text, mimetype="text/plain")


def save_to_file(text):
    with open(TEXT_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def get_db():
    """Відкриває базу і створює таблицю, якщо її ще немає."""
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS messages ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT, created_at TEXT)"
    )
    return conn


def save_to_db(text):
    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO messages (text, created_at) VALUES (?, ?)",
        (text, datetime.now().isoformat(timespec="seconds")),
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id


def read_from_db():
    conn = get_db()
    rows = conn.execute("SELECT id, text, created_at FROM messages").fetchall()
    conn.close()
    return [{"id": r[0], "text": r[1], "created_at": r[2]} for r in rows]


# ---------- маршрути ----------

@app.route("/")
def hello_world():
    """Завдання 2: GET / повертає Hello World!"""
    return "Hello World!"


@app.route("/currency")
def currency():
    """Завдання 3-5: курс валют.

    /currency?today      - курс USD на сьогодні (з API НБУ)
    /currency?yesterday  - курс USD на вчора (з API НБУ)
    /currency?key=value  - будь-які інші параметри: статичне значення
    """
    if "today" in request.args:
        day = date.today()
        rate = get_usd_rate(day)
    elif "yesterday" in request.args:
        day = date.today() - timedelta(days=1)
        rate = get_usd_rate(day)
    else:
        day = date.today()
        rate = STATIC_RATE

    # приклад отримання параметра через request.args.get()
    print("Параметри запиту:", dict(request.args), "key =", request.args.get("key"), flush=True)
    return format_rate("USD", rate, day.strftime("%d.%m.%Y"))


@app.route("/messages", methods=["POST"])
def save_message():
    """Завдання 6: зберігає текст з тіла POST-запиту у файл та sqlite3."""
    text = request.get_data(as_text=True).strip()
    if not text:
        return jsonify({"error": "порожнє тіло запиту"}), 400

    save_to_file(text)
    new_id = save_to_db(text)
    return jsonify({"status": "saved", "id": new_id, "text": text}), 201


@app.route("/messages", methods=["GET"])
def list_messages():
    """Перегляд збережених повідомлень з бази даних."""
    return jsonify(read_from_db())


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
