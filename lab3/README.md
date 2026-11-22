# ЛБ3. Проєктування REST API

## Завдання

Створити веб-сервіс для зберігання каталогу товарів магазину (кожен товар має щонайменше 3 параметри) з REST API:

- ендпоінти `/items` (усі товари) та `/items/<id>` (конкретний товар);
- HTTP Basic аутентифікація, користувачі зберігаються у dictionary / файлі / **sqlite БД**;
- методи GET, POST, PUT, DELETE (для `/items/<id>` POST не потрібен);
- дані у форматі JSON;
- каталог зберігається у dictionary / файлі / **sqlite БД**;
- протестувати в Postman, написати клієнт на `requests`.

Реалізовано варіант **[Hard]**: і користувачі, і каталог зберігаються в sqlite (`shop.db`).
Паролі в базі зберігаються не у відкритому вигляді, а як SHA-256 хеш.

## Файли

| Файл | Що робить |
|------|-----------|
| `app.py` | веб-сервіс на Flask (порт 8000) |
| `client.py` | клієнт на `requests` |
| `postman/Lab3_shop_api.postman_collection.json` | колекція для Postman |

## Модель товару

```json
{"id": 1, "name": "Laptop", "price": 32000.0, "color": "silver", "weight": 1.6}
```

## API

Усі запити потребують заголовок `Authorization: Basic ...`. Без нього (або з неправильним паролем) — `401`.

| Метод | Ендпоінт | Дія | Тіло запиту |
|-------|----------|-----|-------------|
| GET    | `/items` | список усіх товарів | — |
| POST   | `/items` | створити товар (`201`) | `{"name": ..., "price": ..., "color": ..., "weight": ...}` |
| PUT    | `/items` | оновити кілька товарів | `[{"id": 1, "price": 31000}, ...]` |
| DELETE | `/items` | видалити всі товари | — |
| GET    | `/items/<id>` | один товар (`404`, якщо немає) | — |
| PUT    | `/items/<id>` | оновити поля товару | `{"price": 999}` |
| DELETE | `/items/<id>` | видалити товар | — |

`POST /items/<id>` не підтримується — Flask повертає `405 Method Not Allowed`.

Користувачі, які створюються при першому запуску:

| username | password |
|----------|----------|
| admin | admin123 |
| student | nure2026 |

## Запуск

```
pip install -r ../requirements.txt
python app.py
```

При першому запуску створюється `shop.db` з таблицями `users` та `items` і трьома товарами.

## Postman

Import → `postman/Lab3_shop_api.postman_collection.json`. Basic Auth уже задано на рівні колекції,
останній запит у колекції навмисно без авторизації (перевірка `401`).

## Клієнт на requests

```
python client.py list
python client.py get <id>
python client.py add <name> <price> [color] [weight]
python client.py update <id> <поле>=<значення> ...
python client.py delete <id>
python client.py demo
```

### Приклад роботи (реальний вивід)

```
$ python client.py demo
1. Список товарів:
200 [{"id": 1, "name": "Laptop", "price": 32000.0, "color": "silver", "weight": 1.6}, {"id": 2, "name": "Mouse", "price": 650.0, "color": "black", "weight": 0.1}, {"id": 3, "name": "Monitor", "price": 8900.0, "color": "black", "weight": 4.2}]
2. Додаємо товар:
201 {"id": 4, "name": "Keyboard", "price": 1200.0, "color": "white", "weight": 0.8}
3. Товар 4:
200 {"id": 4, "name": "Keyboard", "price": 1200.0, "color": "white", "weight": 0.8}
4. Оновлюємо ціну товару 4:
200 {"id": 4, "name": "Keyboard", "price": 999.0, "color": "white", "weight": 0.8}
5. Видаляємо товар 4:
200 {"deleted": 4}
6. Повторний запит товару 4:
404 {"error": "товар 4 не знайдено"}
7. Запит з неправильним паролем:
401 {"error": "потрібна аутентифікація"}

$ python client.py add Headphones 2100 red 0.3
201 {"id": 5, "name": "Headphones", "price": 2100.0, "color": "red", "weight": 0.3}

$ python client.py update 2 price=700 color=gray
200 {"id": 2, "name": "Mouse", "price": 700.0, "color": "gray", "weight": 0.1}

$ python client.py delete 99
404 {"error": "товар 99 не знайдено"}
```

### Перевірка через curl

```
$ curl -i http://127.0.0.1:8000/items
HTTP/1.1 401 UNAUTHORIZED
Content-Type: application/json
WWW-Authenticate: Basic realm="shop"

{"error":"потрібна аутентифікація"}

$ curl -u admin:admin123 -X POST -H "Content-Type: application/json" -d '{"color":"blue"}' http://127.0.0.1:8000/items
{"error":"потрібні поля name та price"}

$ curl -u student:nure2026 -X PUT -H "Content-Type: application/json" -d '[{"id":1,"price":31000},{"id":3,"color":"white"}]' http://127.0.0.1:8000/items
[{"id":1,"name":"Laptop","price":31000.0,"color":"silver","weight":1.6},{"id":3,"name":"Monitor","price":8900.0,"color":"white","weight":4.2}]

$ curl -u admin:admin123 -X DELETE http://127.0.0.1:8000/items
{"deleted":4}

$ curl -u admin:admin123 http://127.0.0.1:8000/items
[]
```

Вміст таблиці `users` (паролі — хеші):

```
[('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9'),
 ('student', 'c9742ffe026e220afd837b847618bbba9cc8dc22b13772cd6c77fc9640cfc2d0')]
```

Щоб почати з чистого каталогу — видалити `shop.db` і перезапустити сервер.
