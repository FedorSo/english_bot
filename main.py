import telebot as tb
import logging
import json
import random
from conf import api_token

TOKEN = api_token

bot = tb.TeleBot(TOKEN)

try:
    with open("user_data.json", "r", encoding="utf-8") as file:
        user_data = json.load(file)
except FileNotFoundError:
    user_data = {}

@bot.message_handler(commands=["start"])
def handle_start(message):
    logging.info("Command start")
    bot.send_message(message.chat.id, "Hello, i am ready for work!")

@bot.message_handler(commands=["learn"]) # /learn 5
def handle_learn(message):
    logging.info("Command learn")

    user_words = user_data.get(str(message.chat.id), {})
    try:
        words_number = int(message.text.split()[1])
        if words_number > 0:
            ask_translation(message.chat.id, user_words, words_number)
        else:
            ask_translation(message.chat.id, user_words, 1)

    except ValueError:
        bot.send_message(message.chat.id, "Недопустимое количество слов. Попробуйте еще раз.")
    except IndexError:
        bot.send_message(message.chat.id, "Что-то пошло не так. Попробуйте еще раз.")

def ask_translation(chat_id, user_words, words_left):
    if words_left > 0:
        word = random.choice(list(user_words.keys()))
        translation = user_words[word]
        bot.send_message(chat_id, f"Введите перевод слова: {word}.")
        
        bot.register_next_step_handler_by_chat_id(chat_id, check_translation, translation, words_left - 1)

    else:
        bot.send_message(chat_id, "Урок окончен.")

def check_translation(message, excepted_translation, words_left):
    user_translation = message.text.strip().lower()
    if user_translation == excepted_translation.lower():
        bot.send_message(message.chat.id, "Правильно! Молодец!")
    else:
        bot.send_message(message.chat.id, f"Неправильно. Правильный перевод: {excepted_translation}")

    ask_translation(message.chat.id, user_data[str(message.chat.id)], words_left)

@bot.message_handler(commands=["addword"])
def handle_addword(message):
    logging.info("Command addword")
    global user_data
    chat_id = str(message.chat.id)
    user_dict = user_data.get(chat_id, {})

    words = message.text.split()[1:]
    if len(words) == 2:
        try:
            word, translation = words[0]. lower(), words[1].lower()
            user_dict[word] = translation

            user_data[chat_id] = user_dict

            with open("user_data.json", "w", encoding="utf-8") as file:
                json.dump(user_data, file, ensure_ascii=False, indent=4)
            bot.send_message(message.chat.id, "Слово добавлено")
        except Exception as e:
            bot.send_message(message.chat.id, "Произошла ошибка. Попробуйте снова")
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

    # bot.send_message(message.chat.id, text)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    bot.polling(none_stop=True)