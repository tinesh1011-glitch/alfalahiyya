from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from googletrans import Translator

TOKEN = "YOUR_BOT_TOKEN_HERE"

translator = Translator()

async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    translated = translator.translate(text, src='ar', dest='en')
    
    await update.message.reply_text(translated.text)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), translate))

print("Bot is running...")
app.run_polling()
