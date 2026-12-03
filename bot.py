import random
import telebot
from telebot import types

TOKEN = "9236465942:AAGW4GL3wDmFFGEnRQWawj_LQOVhxBqIBYs"
bot = telebot.TeleBot(TOKEN)

WORDS = 
[
    {
        "word": "figure",
        "tj": "шахсияти маъруф, симои шинохта",
        "ru": "известная личность, фигура",
        "example": "He is a well-known figure in modern science.",
    },
    {
        "word": "turn out",
        "tj": "баромадан, маълум шудан, ба воя расидан",
        "ru": "оказаться, вырасти кем-то / каким-то",
        "example": "The speaking test turned out much easier than I expected.",
    },
    {
        "word": "agreed upon",
        "tj": "ба мувофиқа расидашуда, созишшуда",
        "ru": "договорились о, сошлись во мнении",
        "example": "We followed the study schedule we agreed upon last week.",
    },
    {
        "word": "surprised",
        "tj": "дар ҳайрат афтода, тааҷҷубзада",
        "ru": "удивлённый",
        "example": "I was surprised by how quickly my vocabulary improved.",
    },
    {
        "word": "a big no",
        "tj": "қатъиян рад кардан, ҳеҷ гоҳ не",
        "ru": "категорическое нет, ни в коем случае",
        "example": "Using memorized chunks blindly is a big no in IELTS Speaking.",
    },

]

def format_word(item):
    return (
        f"*{item['word']}*\n"
        f"🇹🇯 TJ: {item['tj']}\n"
        f"🇷🇺 RU: {item['ru']}\n"
        f"💬 Example: _{item['example']}_"
    )


@bot.message_handler(commands=["start"])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("/word"))
    bot.send_message(
        message.chat.id,
        "Салом! Это бот для подготовки лексики к IELTS (TJ / RU / EN).\nНажми /word, чтобы получить слово.",
        reply_markup=markup,
    )


@bot.message_handler(commands=["word"])
def send_word(message):
    item = random.choice(WORDS)
    bot.send_message(message.chat.id, format_word(item), parse_mode="Markdown")


bot.infinity_polling(skip_pending=True)
