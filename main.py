import os
import time
import telebot
from keep_alive import keep_alive

BOT_TOKEN = os.environ.get('BOT_TOKEN')

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set.")

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    bot.reply_to(message, "Hello! I'm your Telegram bot. How can I help you?")


@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = (
        "Available commands:\n"
        "/start or /hello — Greet the bot\n"
        "/help — Show this help message\n"
    )
    bot.reply_to(message, help_text)


@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, f"You said: {message.text}")


if __name__ == '__main__':
    keep_alive()
    print("Bot is running...")
    time.sleep(3)
    bot.infinity_polling(skip_pending=True)
