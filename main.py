import telebot

TOKEN = "ВСТАВ_СЮДИ_СВІЙ_ТОКЕН_БОТА"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Бот працює 24/7 🚀")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, f"Ти написала: {message.text}")

bot.polling(non_stop=True)
