import os

# --- Құпия деректер (орта айнымалылары арқылы беріледі) ---
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]
ADMIN_ID = int(os.environ["ADMIN_ID"])  # сенің Telegram ID-ің (@userinfobot-тан біл)

# --- Әкімші мен төлем реквизиті ---
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "")  # @-сіз, мысалы: myusername
KASPI_NUMBER = os.getenv("KASPI_NUMBER", "87000000000")
KASPI_NAME = os.getenv("KASPI_NAME", "Аты Ж.")

# --- Арналар ---
# chat_id: арнаның ID-і (-100... деп басталады). Бот осы арналарда админ болуы керек.
CHANNELS = {
    "anshy": {
        "title": "🏹 Аңшы × Аңшы",
        "price": 500,
        "chat_id": -1000000000001,
        "desc": "Қазақ тіліндегі дыбыстама!",
        "perks": [
            "Барлық сериялар қазақша дыбыстамада",
            "Жаңа сериялар алдымен осында",
            "Жарнамасыз",
            "Бір реттік төлем (мәңгілікке)",
        ],
    },
    "baruto": {
        "title": "🍥 Баруто",
        "price": 500,
        "chat_id": -1000000000002,
        "desc": "Қазақ тіліндегі дыбыстама!",
        "perks": [
            "Барлық сериялар қазақша дыбыстамада",
            "Жаңа сериялар алдымен осында",
            "Жарнамасыз",
            "Бір реттік төлем (мәңгілікке)",
        ],
    },
}
