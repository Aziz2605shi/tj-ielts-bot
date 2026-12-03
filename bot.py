import os
import telebot
from telebot import types

TOKEN = "9236465942:AAGW4GL3wDmFFGEnRQWawj_LQOVhxBqIBYs"

bot = telebot.TeleBot(TOKEN)

WORDS = [
    {
        "word": "achieve",
        "tj": "ба даст овардан",
        "ru": "достигать",
        "example": "If you work hard, you will achieve your goal."
    },
    {
        "word": "confident",
        "tj": "боэътимод",
        "ru": "уверенный",
        "example": "She feels confident before the exam."
    },
    {
        "word": "opportunity",
        "tj": "имконият",
        "ru": "возможность",
        "example": "This is a great opportunity for you."
    },
    {
        "word": "improve",
        "tj": "бехтар кардан",
        "ru": "улучшать",
        "example": "I want to improve my English."
    },
    {
        "word": "believe",
        "tj": "бовар кардан",
        "ru": "верить",
        "example": "I believe in you."
    },
    {
        "word": "create",
        "tj": "сохтан",
        "ru": "создавать",
        "example": "Let's create something new together."
    },
    {
        "word": "decide",
        "tj": "карор кабул кардан",
        "ru": "решать",
        "example": "I need to decide today."
    },
    {
        "word": "support",
        "tj": "дастгири кардан",
        "ru": "поддерживать",
        "example": "My family always supports me."
    },
    {
        "word": "success",
        "tj": "муваффакият",
        "ru": "успех",
        "example": "Success comes with hard work."
    },
    {
        "word": "goal",
        "tj": "максад",
        "ru": "цель",
        "example": "My goal is to speak English fluently."
    }
]

def format_word(item):
    return (
        f"*{item['word']}*\n"
        f"TJ: {item['tj']}\n"
        f"RU: {item['ru']}\n"
        f"Example: _{item['example']}_"
    )

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("/word"))
    markup.add(types.KeyboardButton("/all"))
    bot.send_message(
        message.chat.id,
        "Salom! Welcome to English Bot!\nPress /word to get a new word.",
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.message_handler(commands=['word'])
def send_word(message):
    import random
    item = random.choice(WORDS)
    bot.send_message(message.chat.id, format_word(item), parse_mode="Markdown")

@bot.message_handler(commands=['all'])
def send_all(message):
    for item in WORDS:
        bot.send_message(message.chat.id, format_word(item), parse_mode="Markdown")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, "Press /word to get a new word!")

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()