import os
from telegram.ext import Application, CommandHandler

# Bot Token ពី BotFather
TOKEN = os.environ.get("8469242018:AAEgJz_FnYxBrthRiCUPTMXQ6CnPLSTnUEU")

async def start(update, context):
    await update.message.reply_text("Hello from Render! Bot ដំណើរការហើយ ✅")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
