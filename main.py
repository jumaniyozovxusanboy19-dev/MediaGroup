import random
from telegram import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    InputMediaPhoto,
    Update,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

ADMIN_ID = 7724770063
TOKEN = "8502479410:AAHiVF2axMyiLGCUx1mGhmsbzru58luzjQ8"

buttons = [
    [
        InlineKeyboardButton(text="Send Photo", callback_data="send_photo"),
        InlineKeyboardButton(text="Send Document", callback_data="send_document"),
        InlineKeyboardButton(text="Change Photo", callback_data="change_photo"),
    ],
    [
        InlineKeyboardButton(text="Send Media Group", callback_data="send_group")
    ],
]

# START
async def start_func(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo(
        photo="https://picsum.photos/400/200",
        caption="Hello!!!",
        reply_markup=InlineKeyboardMarkup(buttons),
    )

# TEXT MESSAGE HANDLER
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    words = context.user_data.get("main", [])
    words.append(update.message.text)
    context.user_data["main"] = words
    print(f"{update.message.from_user.username}: {words}")

# INLINE BUTTON HANDLER
async def inline_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "send_document":
        await query.message.reply_document(
            document=open("register_bot.py", "rb"),
            caption="1-dars",
            reply_markup=InlineKeyboardMarkup(buttons),
        )

    elif query.data == "send_photo":
        await query.message.reply_photo(
            photo=f"https://picsum.photos/id/{random.randint(1, 100)}/400/200",
            caption="Random Photo",
            reply_markup=InlineKeyboardMarkup(buttons),
        )

    elif query.data == "change_photo":
        await query.message.edit_media(
            media=InputMediaPhoto(
                media=f"https://picsum.photos/id/{random.randint(1, 100)}/400/200"
            )
        )

        await query.message.edit_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )

    elif query.data == "send_group":
        await query.message.reply_media_group(
            media=[
                InputMediaPhoto(media=open("photos/img.png", "rb")),
                InputMediaPhoto(
                    media=f"https://picsum.photos/id/{random.randint(1, 100)}/400/200"
                ),
                InputMediaPhoto(
                    media=f"https://picsum.photos/id/{random.randint(20, 100)}/400/200"
                ),
                InputMediaPhoto(
                    media=f"https://picsum.photos/id/{random.randint(1, 100)}/400/200"
                ),
                InputMediaPhoto(
                    media=f"https://picsum.photos/id/{random.randint(20, 100)}/400/200"
                ),
            ]
        )


# PHOTO HANDLER
async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file_id = update.message.photo[-1].file_id
    new_file = await context.bot.get_file(file_id)
    await new_file.download_to_drive("photos/user_photo.jpg")



# MAIN
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start_func))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    app.add_handler(CallbackQueryHandler(inline_messages))
    app.add_handler(MessageHandler(filters.PHOTO, photo_handler))

    app.run_polling()

if __name__ == "__main__":
    main()

