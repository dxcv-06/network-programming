"""ЛБ3: REST API каталогу товарів (Flask + sqlite3 + HTTP Basic Auth)."""
import hashlib
import hmac
import os
import sqlite3
from functools import wraps

from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shop.db")

# Користувачі, які створюються при першому запуску (паролі в БД - лише хеші)
DEFAULT_USERS = {"admin": "admin123", "student": "nure2026"}

# Кілька товарів для початкового наповнення каталогу
DEFAULT_ITEMS = [
    {"name": "Laptop", "price": 32000, "color": "silver", "weight": 1.6},
    {"name": "Mouse", "price": 650, "color": "black", "weight": 0.1},
    {"name": "Monitor", "price": 8900, "color": "black", "weight": 4.2},
]

ITEM_FIELDS = ["name", "price", "color", "weight"]


# ---------- база даних ----------

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # доступ до колонок за назвою
    return conn


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def init_db():
    """Створює таблиці та початкові дані, якщо база порожня."""
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS items ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, price REAL NOT NULL, color TEXT, weight REAL)"
    )
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        for username, password in DEFAULT_USERS.items():
            conn.execute("INSERT INTO users VALUES (?, ?)", (username, hash_password(password)))
    if conn.execute("SELECT COUNT(*) FROM items").fetchone()[0] == 0:
        for item in DEFAULT_ITEMS:
            insert_item(conn, item)
    conn.commit()
    conn.close()


def insert_item(conn, data):
    cursor = conn.execute(
        "INSERT INTO items (name, price, color, weight) VALUES (?, ?, ?, ?)",
        (data["name"], data["price"], data.get("color"), data.get("weight")),
    )
    return cursor.lastrowid


def find_item(conn, item_id):
    row = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    return dict(row) if row else None


def update_item_fields(conn, item_id, data):
    """Оновлює лише ті поля, що прийшли у запиті."""
    for field in ITEM_FIELDS:
        if field in data:
            conn.execute(f"UPDATE items SET {field} = ? WHERE id = ?", (data[field], item_id))


# ---------- Basic Auth ----------

def check_user(username, password):
    conn = get_db()
    row = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?", (username,)
    ).fetchone()
    conn.close()
    if row is None:
        return False
    return hmac.compare_digest(row["password_hash"], hash_password(password))


def requires_auth(func):
    """Декоратор: пропускає запит лише з правильним заголовком Authorization: Basic."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_user(auth.username, auth.password):
            response = jsonify({"error": "потрібна аутентифікація"})
            response.status_code = 401
            response.headers["WWW-Authenticate"] = 'Basic realm="shop"'
            return response
        return func(*args, **kwargs)
    return wrapper


def get_json_body():
    """Повертає JSON з тіла запиту або None, якщо його немає."""
    return request.get_json(silent=True)


# ---------- /items ----------

@app.route("/items", methods=["GET"])
@requires_auth
def get_items():
    conn = get_db()
    rows = conn.execute("SELECT * FROM items").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/items", methods=["POST"])
@requires_auth
def create_item():
    data = get_json_body()
    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "потрібні поля name та price"}), 400

    conn = get_db()
    new_id = insert_item(conn, data)
    conn.commit()
    item = find_item(conn, new_id)
    conn.close()
    return jsonify(item), 201


@app.route("/items", methods=["PUT"])
@requires_auth
def update_items():
    """Оновлення кількох товарів: тіло - список об'єктів з полем id."""
    data = get_json_body()
    if not isinstance(data, list):
        return jsonify({"error": "очікується список товарів з полем id"}), 400

    conn = get_db()
    updated = []
    for item in data:
        if "id" in item and find_item(conn, item["id"]):
            update_item_fields(conn, item["id"], item)
            updated.append(item["id"])
    conn.commit()
    items = [find_item(conn, item_id) for item_id in updated]
    conn.close()
    return jsonify(items)


@app.route("/items", methods=["DELETE"])
@requires_auth
def delete_items():
    """Видалення всього каталогу."""
    conn = get_db()
    count = conn.execute("DELETE FROM items").rowcount
    conn.commit()
    conn.close()
    return jsonify({"deleted": count})


# ---------- /items/<id> ----------

@app.route("/items/<int:item_id>", methods=["GET"])
@requires_auth
def get_item(item_id):
    conn = get_db()
    item = find_item(conn, item_id)
    conn.close()
    if item is None:
        return jsonify({"error": f"товар {item_id} не знайдено"}), 404
    return jsonify(item)


@app.route("/items/<int:item_id>", methods=["PUT"])
@requires_auth
def update_item(item_id):
    data = get_json_body()
    if not data:
        return jsonify({"error": "порожнє тіло запиту"}), 400

    conn = get_db()
    if find_item(conn, item_id) is None:
        conn.close()
        return jsonify({"error": f"товар {item_id} не знайдено"}), 404
    update_item_fields(conn, item_id, data)
    conn.commit()
    item = find_item(conn, item_id)
    conn.close()
    return jsonify(item)


@app.route("/items/<int:item_id>", methods=["DELETE"])
@requires_auth
def delete_item(item_id):
    conn = get_db()
    count = conn.execute("DELETE FROM items WHERE id = ?", (item_id,)).rowcount
    conn.commit()
    conn.close()
    if count == 0:
        return jsonify({"error": f"товар {item_id} не знайдено"}), 404
    return jsonify({"deleted": item_id})


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=8000)
