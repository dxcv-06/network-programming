"""ЛБ1, завдання 2: курс валют НБУ за попередній тиждень через requests."""
from datetime import date, timedelta

import requests

NBU_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
CURRENCIES = ["USD", "EUR"]


def get_rate(currency, day):
    """Повертає курс валюти на вказану дату (float)."""
    params = {
        "valcode": currency,
        "date": day.strftime("%Y%m%d"),  # НБУ приймає дату у форматі YYYYMMDD
        "json": "",
    }
    response = requests.get(NBU_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()  # список з одного елемента
    return data[0]["rate"]


def last_week_days(today=None):
    """7 днів, що передують сьогоднішньому (від найстарішого до вчора)."""
    if today is None:
        today = date.today()
    return [today - timedelta(days=i) for i in range(7, 0, -1)]


def get_week_rates(currencies=CURRENCIES):
    """Словник {валюта: [(дата, курс), ...]} за попередній тиждень."""
    days = last_week_days()
    result = {}
    for currency in currencies:
        result[currency] = [(day, get_rate(currency, day)) for day in days]
    return result


if __name__ == "__main__":
    rates = get_week_rates()
    for currency, values in rates.items():
        print(f"Курс {currency} (НБУ) за попередній тиждень:")
        for day, rate in values:
            print(f"  {day.strftime('%d.%m.%Y')}  {rate:.4f} грн")
        print()
