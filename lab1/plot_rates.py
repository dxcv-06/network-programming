"""ЛБ1, завдання 3: графік зміни курсів валют (matplotlib)."""
import matplotlib

matplotlib.use("Agg")  # малюємо у файл, без вікна
import matplotlib.pyplot as plt

from nbu_rates import get_week_rates

OUTPUT_FILE = "rates_chart.png"


def plot(rates, filename=OUTPUT_FILE):
    fig, ax = plt.subplots(figsize=(9, 5))
    for currency, values in rates.items():
        days = [day.strftime("%d.%m") for day, _ in values]
        numbers = [rate for _, rate in values]
        ax.plot(days, numbers, marker="o", label=currency)

    ax.set_title("Курси валют НБУ за попередній тиждень")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Гривень за 1 одиницю валюти")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(filename, dpi=120)
    print(f"Графік збережено у {filename}")


if __name__ == "__main__":
    plot(get_week_rates())
