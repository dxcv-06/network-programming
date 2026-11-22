"""ЛБ1, завдання 4: робота з Telegram через telethon.

Використання:
    python telegram_client.py members <чат або паблік>
    python telegram_client.py send <контакт або чат> <текст повідомлення>

Перед запуском потрібно задати змінні середовища TG_API_ID та TG_API_HASH
(отримуються на https://my.telegram.org -> API development tools).
При першому запуску telethon попросить номер телефону та код з Telegram.
"""
import os
import sys

from telethon import TelegramClient

API_ID = os.environ.get("TG_API_ID")
API_HASH = os.environ.get("TG_API_HASH")


async def print_members(client, chat):
    """Виводить перелік користувачів чату/пабліку."""
    count = 0
    async for user in client.iter_participants(chat):
        name = " ".join(part for part in [user.first_name, user.last_name] if part)
        username = f"@{user.username}" if user.username else "-"
        print(f"{user.id:>12}  {username:<25} {name}")
        count += 1
    print(f"Всього користувачів: {count}")


async def send_message(client, target, text):
    """Надсилає повідомлення контакту або в чат/паблік."""
    await client.send_message(target, text)
    print(f"Повідомлення надіслано до {target}")


def main():
    if not API_ID or not API_HASH:
        print("Задайте змінні середовища TG_API_ID та TG_API_HASH")
        sys.exit(1)
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    command, target = sys.argv[1], sys.argv[2]
    client = TelegramClient("lab1_session", int(API_ID), API_HASH)

    with client:
        if command == "members":
            client.loop.run_until_complete(print_members(client, target))
        elif command == "send":
            text = " ".join(sys.argv[3:]) or "Привіт з ЛБ1!"
            client.loop.run_until_complete(send_message(client, target, text))
        else:
            print(f"Невідома команда: {command}")


if __name__ == "__main__":
    main()
