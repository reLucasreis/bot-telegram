from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = 8668026857:AAH688mUFiu-K2l3iBOvcG9wNcx6Vgm9mYs
GRUPO_DESTINO = 669127098

async def espelhar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.forward_message(
        chat_id=GRUPO_DESTINO,
        from_chat_id=update.effective_chat.id,
        message_id=update.message.message_id
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, espelhar))
app.run_polling()
