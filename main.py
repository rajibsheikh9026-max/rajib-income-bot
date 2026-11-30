
import os
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    uid = message.from_user.id
    users.setdefault(uid, {"balance": 0})

    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("💼 কাজ", "💰 ব্যালেন্স")
    keyboard.add("💳 টাকা উত্তোলন", "📞 যোগাযোগ")

    bot.send_message(
        uid,
        "🎉 স্বাগতম Rajib Income Bot-এ!\nকাজ করে আয় শুরু করুন।",
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda m: m.text == "💼 কাজ")
def tasks(message):
    bot.send_message(
        message.chat.id,
        "📋 বর্তমানে কোনো যাচাইকৃত কাজ যোগ করা হয়নি।"
    )

@bot.message_handler(func=lambda m: m.text == "💰 ব্যালেন্স")
def balance(message):
    uid = message.from_user.id
    amount = users.get(uid, {}).get("balance", 0)
    bot.send_message(message.chat.id, f"আপনার ব্যালেন্স: ৳{amount}")

@bot.message_handler(func=lambda m: m.text == "💳 টাকা উত্তোলন")
def withdraw(message):
    bot.send_message(
        message.chat.id,
        "bKash নম্বর ও উত্তোলনের পরিমাণ লিখে Admin-এর কাছে আবেদন করুন।"
    )

@bot.message_handler(func=lambda m: m.text == "📞 যোগাযোগ")
def contact(message):
    bot.send_message(message.chat.id, "Admin-এর সঙ্গে যোগাযোগ করুন।")

bot.infinity_polling()
