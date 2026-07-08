import telebot, time, os, random
from setting import API_TOKEN
from bot_logic import get_facts, get_problems, get_advice
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
        name = message.from_user.first_name
        bot.reply_to(message, f'Привет, {name}! Я бот {bot.get_me().first_name}! /start, /hello, /bye, /bad_enveroment, /good_enveroment ')

@bot.message_handler(commands=['bye'])
def send_bye(message):
        bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['facts'])
def send_facts(message):
    bot.reply_to(message, get_facts())

@bot.message_handler(commands=['problem'])
def send_problem(message):
    bot.reply_to(message, get_problems() )

@bot.message_handler(commands=['advice'])
def send_advice(message):
    bot.reply_to(message, get_advice() )

@bot.message_handler(commands=['bad_enveroment'])
def send_bad_enveroment(message):
    image_path = random.choice(os.listdir('images/bad'))
    with open('images/bad/' + image_path, 'rb') as image:
        bot.send_photo(message.chat.id, image)

@bot.message_handler(commands=['good_enveroment'])
def send_good_enveroment(message):
    image_path = random.choice(os.listdir('images/good'))
    with open('images/good/' + image_path, 'rb') as image:
        bot.send_photo(message.chat.id, image)

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "В этом боте есть такие комнды:\n/start и /hello - приветствие;\n/bye - прощание;\n/facts - факты о глобальном потеплении;\n/problem - причины глобального потепления;\n/advice - советы по борьбе с глобальным потеплением;\n/good_enveroment - показывает хорошие картинки;\n/bad_enveroment - показывает плохие картинки")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message,f" К сожаленью такой команды нет: {message.text}! Воспользуйтесь командой /help чтобы узнать какие команды есть")

bot.polling()