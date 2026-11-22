"""ЛБ1, завдання 5: Telegram-бот з командами /menu, /whisper, /scream.

Бот повторює (echo) повідомлення користувача:
  /scream  - далі відповідає ВЕЛИКИМИ літерами
  /whisper - далі відповідає маленькими літерами
  /menu    - показує меню з inline-кнопками (дві сторінки)

Токен бота береться зі змінної середовища BOT_TOKEN (видає @BotFather).
"""
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# Чи "кричить" бот зараз
screaming = False

FIRST_MENU = "<b>Меню 1</b>\n\nПросте меню з кнопкою."
SECOND_MENU = "<b>Меню 2</b>\n\nДруге меню з двома кнопками."
NEXT_BUTTON = "Далі"
BACK_BUTTON = "Назад"
DOCS_BUTTON = "Документація Bot API"

FIRST_MENU_MARKUP = InlineKeyboardMarkup([
    [InlineKeyboardButton(NEXT_BUTTON, callback_data=NEXT_BUTTON)],
])
SECOND_MENU_MARKUP = InlineKeyboardMarkup([
    [InlineKeyboardButton(BACK_BUTTON, callback_data=BACK_BUTTON)],
    [InlineKeyboardButton(DOCS_BUTTON, url="https://core.telegram.org/bots/api")],
])


def transform(text, scream):
    """Повертає текст великими або маленькими літерами."""
    return text.upper() if scream else text.lower()


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    print(f"{message.from_user.first_name} написав: {message.text}")
    await message.reply_text(transform(message.text, screaming))


async def scream(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global screaming
    screaming = True
    await update.message.reply_text("ТЕПЕР Я КРИЧУ!")


async def whisper(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global screaming
    screaming = False
    await update.message.reply_text("тепер я шепочу...")


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        FIRST_MENU, parse_mode=ParseMode.HTML, reply_markup=FIRST_MENU_MARKUP
    )


async def button_tap(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обробка натискання inline-кнопок меню."""
    query = update.callback_query
    if query.data == NEXT_BUTTON:
        text, markup = SECOND_MENU, SECOND_MENU_MARKUP
    else:
        text, markup = FIRST_MENU, FIRST_MENU_MARKUP

    await query.answer()  # прибирає "годинник" на кнопці
    await query.edit_message_text(text, parse_mode=ParseMode.HTML, reply_markup=markup)


def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        print("Задайте змінну середовища BOT_TOKEN")
        return

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("scream", scream))
    app.add_handler(CommandHandler("whisper", whisper))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(CallbackQueryHandler(button_tap))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Бот запущено. Ctrl+C для зупинки.")
    app.run_polling()


if __name__ == "__main__":
    main()
