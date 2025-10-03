import telebot as tb
import logging
from conf import api_token

TOKEN = api_token

bot = tb.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])

def handle_start(message):
    bot.send_message(message.chat.id, "Hello, i am ready for work!")


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    bot.polling(none_stop=True)