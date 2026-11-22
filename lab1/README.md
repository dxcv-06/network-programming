# ЛБ1. Робота з HTTP протоколом, запитами та публічними API

## Завдання

1. **[Easy]** Отримати курс валют НБУ за попередній тиждень за допомогою Postman.
2. **[Easy]** Те саме з використанням python-бібліотеки `requests`.
3. **[Easy-Medium]** Побудувати графік зміни курсів валют за допомогою `matplotlib`.
4. **[Medium]** За допомогою `telethon`: отримати перелік користувачів чату/пабліку; надіслати повідомлення контакту або в чат.
5. **[Hard]** На основі Telegram Bot API створити бота з командами `menu`, `whisper`, `scream`.

## Файли

| Файл | Що робить |
|------|-----------|
| `postman/NBU_rates.postman_collection.json` | колекція Postman (завдання 1) |
| `nbu_rates.py` | курси USD та EUR за 7 попередніх днів через `requests` (завдання 2) |
| `plot_rates.py` | будує графік і зберігає його у `rates_chart.png` (завдання 3) |
| `telegram_client.py` | клієнт `telethon`: учасники чату та надсилання повідомлення (завдання 4) |
| `bot.py` | Telegram-бот на `python-telegram-bot` (завдання 5) |

## API НБУ

Курс однієї валюти на дату:

```
GET https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=USD&date=20261120&json
```

```json
[{"r030":840,"txt":"Долар США","rate":45.0532,"cc":"USD","exchangedate":"20.11.2026","special":"N"}]
```

Для діапазону дат (використовується в Postman) є ендпоінт
`https://bank.gov.ua/NBU_Exchange/exchange_site?start=YYYYMMDD&end=YYYYMMDD&valcode=usd&json`.

## 1. Postman

1. Postman → **Import** → вибрати `postman/NBU_rates.postman_collection.json`.
2. Відкрити запит «USD за попередній тиждень» → **Send**.

Дати `start` і `end` (попередній тиждень) обчислюються автоматично у Pre-request Script колекції.

## 2. requests

```
pip install -r ../requirements.txt
python nbu_rates.py
```

Приклад виводу (запуск 22.11.2026):

```
Курс USD (НБУ) за попередній тиждень:
  15.11.2026  45.3849 грн
  16.11.2026  45.4274 грн
  17.11.2026  45.3918 грн
  18.11.2026  45.3436 грн
  19.11.2026  45.2020 грн
  20.11.2026  45.0532 грн
  21.11.2026  45.0532 грн

Курс EUR (НБУ) за попередній тиждень:
  15.11.2026  50.3379 грн
  16.11.2026  50.2220 грн
  17.11.2026  49.9881 грн
  18.11.2026  49.8561 грн
  19.11.2026  49.5717 грн
  20.11.2026  49.5335 грн
  21.11.2026  49.5335 грн
```

## 3. Графік (matplotlib)

```
python plot_rates.py
```

```
Графік збережено у rates_chart.png
```

![Графік курсів](rates_chart.png)

## 4. telethon

1. Отримати `api_id` та `api_hash` на <https://my.telegram.org> → *API development tools*.
2. Задати змінні середовища та запустити:

```
set TG_API_ID=1234567
set TG_API_HASH=0123456789abcdef0123456789abcdef

python telegram_client.py members <назва_або_посилання_на_чат>
python telegram_client.py send <@username_або_чат> Привіт!
```

При першому запуску telethon попросить номер телефону і код підтвердження,
після чого збереже сесію у файл `lab1_session.session` (він у `.gitignore`).

> Для перегляду учасників потрібно бути учасником чату; у великих каналах Telegram
> віддає список лише адміністраторам.

## 5. Telegram-бот

Бот повторює повідомлення користувача:

- `/scream` — далі відповідає ВЕЛИКИМИ літерами;
- `/whisper` — далі відповідає маленькими літерами;
- `/menu` — показує меню з inline-кнопками «Далі» / «Назад» та посиланням на документацію Bot API.

Запуск:

1. Створити бота у [@BotFather](https://t.me/BotFather) командою `/newbot` і скопіювати токен.
2. Запустити:

```
set BOT_TOKEN=123456:ABC...
python bot.py
```

3. Написати боту в Telegram: `/menu`, `/scream`, будь-який текст, `/whisper`, текст.
