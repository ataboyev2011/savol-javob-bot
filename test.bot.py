from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = ""

SAVOL = "Python da str nima?"

variantlar = [
    ("Matn", "A"),
    ("Butun son", "B"),
    ("Oddiy son", "C"),
]

javob = "A"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    royhat = []

    for matn, qiymat in variantlar:
        royhat.append(
            [InlineKeyboardButton(matn, callback_data=qiymat)]
        )

    javob_berish = InlineKeyboardMarkup(royhat)

    await update.message.reply_text(SAVOL, reply_markup=javob_berish)


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == javob:
        await query.edit_message_text("Siz togri javobni topdingiz")
    else:
        await query.edit_message_text("Siz notogri javobni tanladingiz")


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    app.run_polling()


if __name__ == "__main__":
    main()
