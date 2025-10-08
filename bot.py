
import os
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv('BOT_TOKEN')  # set your bot token in env
WEBAPP_URL = os.getenv('WEBAPP_URL', 'https://your-domain-or-ngrok.example/')  # public URL of Flask app

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([[
        InlineKeyboardButton(text="Открыть Gifts Battle", web_app=WebAppInfo(url=WEBAPP_URL))
    ]])
    await update.message.reply_text("Открой мини-приложение:", reply_markup=keyboard)

def main():
    if not BOT_TOKEN:
        raise RuntimeError("Set BOT_TOKEN env variable")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
