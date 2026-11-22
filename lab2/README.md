# ЛБ2. Веб-сервер на Python (Flask)

## Завдання

1. **[Easy]** Встановити веб-фреймворк і запустити веб-сервер на порту 8000.
2. **[Easy]** Обробка GET: повертати рядок `Hello World!`.
3. **[Easy-Medium]** GET зі шляхом і параметрами (`/currency?today&key=value`) — повертати статичний курс, наприклад `USD - 41,5`. Параметри читати через `request.args.get()`.
4. **[Medium]** Залежно від заголовка `Content-Type` (`application/json` чи `application/xml`) повертати JSON або XML, без заголовка — звичайний текст.
5. **[Medium-Hard]** `/currency?today` та `/currency?yesterday` — курс USD на сьогодні / вчора, який динамічно запитується з API НБУ.
6. **[Hard]** Обробка POST: текст з тіла запиту зберігати на сервері **у файл** і **у базу sqlite3**.

Використано фреймворк **Flask**. Увесь сервер — у файлі `app.py`.

## Маршрути

| Метод | Шлях | Опис |
|-------|------|------|
| GET  | `/` | `Hello World!` |
| GET  | `/currency?today` | курс USD на сьогодні (НБУ) |
| GET  | `/currency?yesterday` | курс USD на вчора (НБУ) |
| GET  | `/currency?<будь-що інше>` | статичний курс `USD - 41,5` |
| POST | `/messages` | зберегти текст з тіла запиту у `messages.txt` та `messages.db` |
| GET  | `/messages` | переглянути збережені повідомлення з бази |

Формат відповіді `/currency` визначається заголовком `Content-Type`:

- `application/json` → JSON;
- `application/xml` → XML;
- немає заголовка → текст `USD - 45,0532`.

## Запуск

```
pip install -r ../requirements.txt
python app.py
```

```
 * Serving Flask app 'app'
 * Running on http://127.0.0.1:8000
```

Запити можна робити з браузера, Postman (колекція `postman/Lab2_web_server.postman_collection.json`) або `curl`.

## Приклади (реальний вивід, 22.11.2026)

```
$ curl http://127.0.0.1:8000/
Hello World!

$ curl "http://127.0.0.1:8000/currency?key=value"
USD - 41,5

$ curl -H "Content-Type: application/json" "http://127.0.0.1:8000/currency?key=value"
{"currency":"USD","date":"22.11.2026","rate":41.5}

$ curl "http://127.0.0.1:8000/currency?today&key=value"
USD - 45,0532

$ curl -H "Content-Type: application/json" "http://127.0.0.1:8000/currency?today"
{"currency":"USD","date":"22.11.2026","rate":45.0532}

$ curl -H "Content-Type: application/xml" "http://127.0.0.1:8000/currency?yesterday"
<?xml version="1.0" encoding="UTF-8"?>
<rate><currency>USD</currency><value>45.0532</value><date>21.11.2026</date></rate>
```

POST-запит (текст у тілі):

```
$ curl -X POST -H "Content-Type: text/plain" --data "Hello from curl" http://127.0.0.1:8000/messages
{"id":1,"status":"saved","text":"Hello from curl"}
```

Те саме з кирилицею через `requests`:

```python
>>> import requests
>>> r = requests.post("http://127.0.0.1:8000/messages", data="Привіт, сервере!".encode("utf-8"))
>>> r.status_code, r.text
(201, '{"id":2,"status":"saved","text":"Привіт, сервере!"}\n')
```

Порожнє тіло → помилка 400:

```
{"error":"порожнє тіло запиту"}
```

Перегляд збереженого:

```
$ curl http://127.0.0.1:8000/messages
[{"created_at":"2026-11-22T19:37:06","id":1,"text":"Hello from curl"},{"created_at":"2026-11-22T19:37:06","id":2,"text":"Привіт, сервере!"}]
```

Вміст файлу `messages.txt` після цих запитів:

```
Hello from curl
Привіт, сервере!
```

Таблиця `messages` у `messages.db`:

```
[(1, 'Hello from curl', '2026-11-22T19:37:06'), (2, 'Привіт, сервере!', '2026-11-22T19:37:06')]
```

У консолі сервера видно параметри запиту, отримані через `request.args.get()`:

```
Параметри запиту: {'today': ''} key = None
127.0.0.1 - - [22/Nov/2026 19:37:06] "GET /currency?today HTTP/1.1" 200 -
```

> У тексті завдання в п.5 вказано порт `800` — очевидно, це опечатка, сервер працює на `8000`, як у п.1.
