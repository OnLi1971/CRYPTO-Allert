import requests
import time
from telegram import Bot

# ==== KONFIGURACE ====
API_KEY = "TV_API_KEY"  # Zde doplň TradingView API (nebo použij knihovnu/scraper)
TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID"
SYMBOL = "BTCUSDT"  # Symbol k sledování
INTERVAL = "4h"
THRESHOLD_RSI = 30  # Ukazatel RSI pod kterým se upozorní (příklad)
# ======================

bot = Bot(token=TELEGRAM_TOKEN)

def get_indicator_data(symbol, interval):
    # Sem doplnit reálné API nebo scraping indikátoru (např. RSI)
    # Zde jen testovací hodnota
    return {"rsi": 28.5}

def main():
    while True:
        data = get_indicator_data(SYMBOL, INTERVAL)
        rsi = data["rsi"]
        if rsi < THRESHOLD_RSI:
            bot.send_message(chat_id=TELEGRAM_CHAT_ID,
                             text=f"📈 RSI na {SYMBOL} ({INTERVAL}) je {rsi} – možný bullish setup!")
        time.sleep(300)  # 5 minut

if __name__ == "__main__":
    main()
