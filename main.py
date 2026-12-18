import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler, ContextTypes
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 تحليل الشارت", callback_data="analysis")],
        [
            InlineKeyboardButton("⏱ 5 ثواني", callback_data="5"),
            InlineKeyboardButton("⏱ 8 ثواني", callback_data="8"),
            InlineKeyboardButton("⏱ 12 ثانية", callback_data="12")
        ]
    ]
    await update.message.reply_text(
        "👋 أهلاً بك في Imad Signals\n\n"
        "🤖 بوت إشارات Pocket Option العربي\n"
        "اختر مدة الصفقة:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "analysis":
        await query.message.reply_text(
            "📸 أرسل صورة الشارت حتى نحدد الاتجاه."
        )
    else:
        await query.message.reply_text(
            f"✅ اخترت مدة {query.data} ثوانٍ.\n"
            "هذه واجهة تجريبية وليست إشارة تداول مؤكدة."
        )

def main():
    token = os.environ["BOT_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
