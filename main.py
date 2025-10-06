import telebot as tb
import logging
import json
from conf import api_token

TOKEN = api_token

bot = tb.TeleBot(TOKEN)

with open("user_data.json", "r", encoding="utf-8") as file:
    user_data = json.load(file)

@bot.message_handler(commands=["start"])
def handle_start(message):
    logging.info("Command start")
    bot.send_message(message.chat.id, "Hello, i am ready for work!")

@bot.message_handler(commands=["learn"])
def handle_learn(message):
    logging.info("Command learn")
    bot.send_message(message.chat.id, "Обучение сейчас начнется")

@bot.message_handler(commands=["addword"])
def handle_addword(message):
    logging.info("Command addword")
    global user_data
    chat_id = message.chat.id
    user_dict = user_data.get(chat_id, {})

    words = message.text.split()[1:]
    if len(words) == 2:
        word, translation = words[0]. lower(), words[1].lower()
        user_dict[word] = translation

        user_data[chat_id] = user_dict

        with open("user_data.json", "w", encoding="utf-8") as file:
            json.dump(user_data, file, ensure_ascii=False, indent=4)
        bot.send_message(message.chat.id, "Слово добавлено")
    else:
        bot.send_message(message.chat.id, "Произошла ошибка. Попробуйте снова")


@bot.message_handler(func=lambda message: True)
def handle_questions(message):
    text = message.text.lower()
    if text == "what is your name?":
        bot.send_message(message.chat.id, "I don't have a name yet")
    if text == "what you doing?":
        bot.send_message(message.chat.id, "I am a bot for learning English words")
    if text == "how are you?":
        bot.send_message(message.chat.id, "I am okay")
    if text == "tell me a joke?":
        bot.send_message(message.chat.id, "I have a bad sense of humor, I advise you to ask about it on the Internet.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    bot.polling(none_stop=True)