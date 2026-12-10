import telebot
from telebot import types
import os

# Твой токен от BotFather (замени на свой, если нужно)
TOKEN = '9247322273:AAHGN2_Pr0IxOMdFjyLGmG0z5YdWix_ds8E'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🛒 Купить UC")
    markup.add(btn1)
    bot.send_message(message.chat.id, "Привет! Выбери действие:", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "🛒 Купить UC")
def buy_uc(message):
    bot.send_message(message.chat.id, "Напиши свой ID в PUBG:")

print("Бот запущен...")
bot.polling(none_stop=True)
