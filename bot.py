from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8565560820:AAFGJ5IbTcNGD3ycBydQLX77JV06_04Avxc"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Social Media", callback_data="social")],
        [InlineKeyboardButton("Website", callback_data="website")],
        [InlineKeyboardButton("News", callback_data="news")],
        [InlineKeyboardButton("Help", callback_data="help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Please choose an option:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "social":
        keyboard = [
            [InlineKeyboardButton("Instagram", callback_data="instagram")],
            [InlineKeyboardButton("YouTube", callback_data="youtube")],
            [InlineKeyboardButton("Discord", callback_data="discord")],
            [InlineKeyboardButton("TikTok", callback_data="tiktok")]
        ]
        await query.edit_message_text("Choose a social media platform:",
                                      reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if query.data == "instagram":
        await query.edit_message_text("Instagram:\nhttps://www.instagram.com/stickman_world_988")
        return

    if query.data == "youtube":
        await query.edit_message_text("YouTube:\nhttps://www.youtube.com/@stickman-world-o6i")
        return

    if query.data == "discord":
        await query.edit_message_text("Discord:\n(insert your Discord link here)")
        return

    if query.data == "tiktok":
        await query.edit_message_text("TikTok:\nhttps://www.tiktok.com/@stickman_world_789")
        return

    if query.data == "website":
        await query.edit_message_text("Website:\nhttps://octopus-roadrunner-wz4x.squarespace.com/")
        return

    if query.data == "news":
        await query.edit_message_text("News:\nhttps://octopus-roadrunner-wz4x.squarespace.com/")
        return

    if query.data == "help":
        keyboard = [[InlineKeyboardButton("OK", callback_data="ok_help")]]
        await query.edit_message_text(
            "How to use Stickman World Bot:\nClick Website.\nClick Social Media.\nClick News.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    if query.data == "ok_help":
        keyboard = [
            [InlineKeyboardButton("Social Media", callback_data="social")],
            [InlineKeyboardButton("Website", callback_data="website")],
            [InlineKeyboardButton("News", callback_data="news")],
            [InlineKeyboardButton("Help", callback_data="help")]
        ]
        await query.edit_message_text("Please choose an option:",
                                      reply_markup=InlineKeyboardMarkup(keyboard))
        return

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling()

if __name__ == "__main__":
    main()
