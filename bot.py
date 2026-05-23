import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import os

TOKEN = os.getenv("8678774298:AAHHNUP2v72df_MU2Ne2KT720WXb_gvDwtU")
bot = telebot.TeleBot(TOKEN)

# ---------------- START ----------------
@bot.message_handler(commands=['start'])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    start_btn = KeyboardButton("🚀 شروع")
    markup.add(start_btn)

    bot.send_message(
        message.chat.id,
        "سلام رفیق ممنون که بهمون اعتماد میکنی!💫✨",
        reply_markup=markup
    )

# ---------------- MAIN MENU ----------------
@bot.message_handler(func=lambda m: m.text == "🚀 شروع")
def main_menu(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    buy = KeyboardButton("⚡️ خرید سرویس")
    support = KeyboardButton("❤️ پشتیبانی")

    markup.add(buy)
    markup.add(support)

    bot.send_message(
        message.chat.id,
        "یکی از گزینه‌ها رو انتخاب کن:",
        reply_markup=markup
    )

# ---------------- PACKAGES ----------------
@bot.message_handler(func=lambda m: m.text == "⚡️ خرید سرویس")
def buy(message):

    text = (
        "📦 پکیج‌ها:\n\n"
        "• 1 گیگ – کاربر و زمان نامحدود — ۲۱۰.۰۰۰ تومان\n"
        "• 2 گیگ – (۲٪ تخفیف) — ۴۱۰.۰۰۰ تومان\n"
        "• 3 گیگ – (۵٪ تخفیف) — ۶۰۰.۰۰۰ تومان\n"
        "• 5 گیگ – (۱۰٪ تخفیف) — ۹۵۰.۰۰۰ تومان\n"
        "• 10 گیگ – (۱۱٪ تخفیف) — ۱.۸۵۰.۰۰۰ تومان\n"
        "• 20 گیگ – (۱۵٪ تخفیف) — ۳.۶۰۰.۰۰۰ تومان\n\n"
    )

    payment = (
        "💳 شماره کارت:\n"
        "6219-8610-9009-1496\n\n"
        "👤 به نام:\n"
        "Alireza Torabi\n\n"
        "📩 لطفا رسید رو به آیدی زیر ارسال کنید:\n"
        "@lightindarkness9\n\n"
        "⚡️ بعد از تایید، سرویس برای شما ارسال میشه ❤️"
    )

    bot.send_message(message.chat.id, text + payment)

# ---------------- SUPPORT ----------------
@bot.message_handler(func=lambda m: m.text == "❤️ پشتیبانی")
def support(message):

    bot.send_message(
        message.chat.id,
        "دوست خوب من ،اگر ۶ ساعت از رسیدی که ارسال کردی گذشت و برات سرویس ارسال نشد...بهم پیام بده❤️✨\n\n@lightindarkness9"
    )

# ---------------- RUN ----------------
bot.infinity_polling()
