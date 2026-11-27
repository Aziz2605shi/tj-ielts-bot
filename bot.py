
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
        "tj": "«не»-и қатъӣ, радди қатъӣ",
        "ru": "категорическое «нет», твёрдое «нет»",
        "example": "Skipping daily practice is a big no if you want a high score.",
    },
    {
        "word": "embarrassed",
        "tj": "хиҷолатзада, шармандашуда, нороҳат",
        "ru": "смущённый, испытывающий неловкость",
        "example": "She felt a bit embarrassed when she forgot a simple word.",
    },
    {
        "word": "must-have",
        "tj": "ҳатмӣ, зарурӣ, беҳамто",
        "ru": "обязательный, незаменимый",
        "example": "A good notebook is a must-have for IELTS preparation.",
    },
    {
        "word": "make use of",
        "tj": "истифода бурдан, кор фармудан",
        "ru": "использовать, применять",
        "example": "You should make use of free speaking practice every day.",
    },
    {
        "word": "tops",
        "tj": "аз ҳама беҳтар, бартарӣ дорад, пеш мегузарад",
        "ru": "превосходит, опережает",
        "example": "Consistent daily habit tops cramming right before the exam.",
    },
    {
        "word": "get the hang of",
        "tj": "сарфаҳм рафтан, маҳорати онро ёфтан",
        "ru": "разобраться в чём-то, уловить суть",
        "example": "It took me two days to get the hang of the new format.",
    },
    {
        "word": "part and parcel",
        "tj": "қисми ҷудонашаванда",
        "ru": "неотъемлемая часть",
        "example": "Mistakes are part and parcel of learning a foreign language.",
    },
    {
        "word": "look up",
        "tj": "ҷустуҷӯ кардан (дар луғат)",
        "ru": "искать (слово)",
        "example": "I always look up unfamiliar words and write down examples.",
    },
    {
        "word": "elated",
        "tj": "хеле шод, саршор аз хушҳолӣ",
        "ru": "в восторге, окрылённый",
        "example": "He felt elated after getting his target IELTS score.",
    },
    {
        "word": "the in-thing",
        "tj": "мӯди рӯз, чизи маъмулу нав",
        "ru": "модная штука, тренд",
        "example": "Short daily micro-learning is the in-thing among students.",
    },
    {
        "word": "strong forte",
        "tj": "ҷиҳати қавӣ, ҳунари асосӣ",
        "ru": "сильная сторона, конёк",
        "example": "Explaining ideas clearly is my strong forte in interviews.",
    },
    {
        "word": "thrilled to bits",
        "tj": "бениҳоят хурсанд, сахт шод",
        "ru": "безмерно рад, в полном восторге",
        "example": "I was thrilled to bits when my first bot started working.",
    },
    {
        "word": "scared out of my mind",
        "tj": "аз ҳад зиёд тарсида, сахт ҳаросзада",
        "ru": "до смерти напуган",
        "example": "I was scared out of my mind before my very first English speech.",
    },
    {
        "word": "travel agents",
        "tj": "агентҳои сайёҳӣ",
        "ru": "турагенты",
        "example": "Travel agents help compare flights and hotel packages.",
    },
    {
        "word": "brochures",
        "tj": "брошюраҳо, варақаҳои иттилоотӣ",
        "ru": "брошюры, буклеты",
        "example": "We picked up university brochures at the education fair.",
    },
    {
        "word": "check-in desk",
        "tj": "нуқтаи бақайдгирӣ (дар фурудгоҳ)",
        "ru": "стойка регистрации",
        "example": "We arrived at the check-in desk two hours before departure.",
    },
    {
        "word": "passport control",
        "tj": "назорати шиноснома",
        "ru": "паспортный контроль",
        "example": "Passport control took only ten minutes early in the morning.",
    },
    {
        "word": "departure lounge",
        "tj": "толори интизории парвоз",
        "ru": "зал ожидания вылета",
        "example": "I reviewed vocabulary in the departure lounge before boarding.",
    },
]


@bot.message_handler(commands=["start"])
def send_welcome(message):
    text = (
        "Салом! / Привет!\n\n"
        "Я бот для подготовки к IELTS с пояснениями на таджикском и русском языках.\n\n"
        "Напиши /word — чтобы получить слово дня и пример.\n"
        "Напиши /help — чтобы увидеть список команд."
    )
    bot.reply_to(message, text)


@bot.message_handler(commands=["help"])
def send_help(message):
    bot.reply_to(
        message,
        "Доступные команды:\n"
        "/start — начать работу\n"
        "/word — случайное слово для IELTS с переводом на TJ и RU",
    )


@bot.message_handler(commands=["word"])
def send_word(message):
    item = random.choice(WORDS)
    text = (
        f"Слово: *{item['word']}*\n"
        f"Тоҷикӣ: {item['tj']}\n"
        f"Русский: {item['ru']}\n\n"
        f"Пример: _{item['example']}_"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")


print("Бот запущен...")
bot.infinity_polling()
