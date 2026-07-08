import telebot, time, os, random
from setting import API_TOKEN
from bot_logic import get_facts
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
        name = message.from_user.first_name
        bot.reply_to(message, f'Привет, {name}! Я бот {bot.get_me().first_name}! /start, /hello, /bye')

@bot.message_handler(commands=['bye'])
def send_bye(message):
        bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['facts'])
def send_facts(message):
    bot.reply_to(message, get_facts())

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message,f" К сожаленью такой команды нет: {message.text}! Воспользуйтесь командой /help чтобы узнать какие команды есть")

bot.polling()