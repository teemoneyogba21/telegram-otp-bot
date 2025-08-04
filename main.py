import requests
from bs4 import BeautifulSoup
from telegram import Update, Bot
from telegram.ext import Updater, CommandHandler, CallbackContext

TELEGRAM_TOKEN = '8261249645:AAHKZU8xNzP3V5FmAQOO9CBkDIukjVnstgw'
CHAT_ID = '8103868210'
IVASMS_EMAIL = 'tmoneydavid2@gmail.com'
IVASMS_PASSWORD = 'Davidmicheal21'

session = requests.Session()

def login_to_ivasms():
    login_url = "https://www.ivasms.com/login"
    dashboard_url = "https://www.ivasms.com/portal/live/dashboard"
    payload = {
        "email": IVASMS_EMAIL,
        "password": IVASMS_PASSWORD
    }
    session.post(login_url, data=payload)
    dashboard = session.get(dashboard_url)
    return "Logout" in dashboard.text

def get_otp():
    url = "https://www.ivasms.com/portal/live/my_sms"
    response = session.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    messages = soup.find_all("tr")

    for row in messages[1:]:
        cells = row.find_all("td")
        if len(cells) >= 6:
            message = cells[5].text.strip()
            if "WhatsApp code" in message:
                return message
    return "❌ OTP not found in any message."

def start(update: Update, context: CallbackContext):
    update.message.reply_text("🤖 Bot is running...")

def otp(update: Update, context: CallbackContext):
    update.message.reply_text("🔐 Logging in...")
    if login_to_ivasms():
        update.message.reply_text("🌐 Getting SMS page...")
        code = get_otp()
        update.message.reply_text(code)
    else:
        update.message.reply_text("❌ Login failed.")

def main():
    bot = Bot(token=TELEGRAM_TOKEN)
    updater = Updater(bot=bot, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("otp", otp))

    updater.start_polling()
    updater.idle()

if name == 'main':
    main()￼Enter
