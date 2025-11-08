
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from datetime import datetime, timezone

TOKEN = "8281911512:AAF-_xB7SyEWzFghrF0XBazi_BuQIvQoWek"

LATITUDE = 41.254729
LONGITUDE = 71.542915
MANZIL_TEXT = "📍 Manzil: Kosonsoy bozor ichi, eski detskimirdan 50 metr tevada, padvalda."

START_TIME = datetime.now(timezone.utc)

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    if update.message.date < START_TIME:
        return

    text = update.message.text.lower()
    if "manzil" in text:
        await update.message.reply_location(
            latitude=LATITUDE,
            longitude=LONGITUDE,
            reply_to_message_id=update.message.message_id
        )
        await update.message.reply_text(
            MANZIL_TEXT,
            reply_to_message_id=update.message.message_id
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))
    print("🤖 Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
