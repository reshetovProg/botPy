import telebot
from telebot import types

TELEBOT_TOKEN = "9169979135:AAFOSAOT-_pyL4Pn0M4iTloQs80-EFCYEVg"

bot = telebot.TeleBot(TELEBOT_TOKEN)


@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id, "Привет ✌️ ")
@bot.message_handler(commands=['hello'])
def hello_message(message):
    bot.send_message(message.chat.id, "Hello")

@bot.message_handler(content_types=['text'])
def message_reply(message):
    if message.text == "анекдот":
        bot.send_message(message.chat.id, "анекдотик")

bot.infinity_polling()
