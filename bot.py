from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Haan bhai! Welcome. Kuch poochna hai toh message kar.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    
    if "hi" in text or "hello" in text:
        await update.message.reply_text("Aur bhai! Kaise ho?")
    elif "price" in text or "rate" in text:
        await update.message.reply_text("Bhai, hamare sabhi services free hain!")
    elif "help" in text:
        await update.message.reply_text("Tujhe kya madad chahiye? Mujhe bata.")
    else:
        await update.message.reply_text("Muje ye samajh nahi aaya. 'help' try kar.")

if __name__ == '__main__':
    app = ApplicationBuilder().token("8958184202:AAEVTP-AGOsV28i7BC-xFTpWcy9jdlDtMHA").build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot chalu ho gaya hai...")
    app.run_polling()
