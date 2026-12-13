from keep_alive import start_24_7
start_24_7()

import os
import telebot
from telebot import types

TOKEN = os.getenv('BOT_TOKEN')
if not TOKEN:
    raise ValueError("BOT_TOKEN muhit o'zgaruvchisi topilmadi!")

bot = telebot.TeleBot(TOKEN)

users_data = {}

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton('🧮 Kalkulyatorni ochish'))
    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! Men kalkulyator botiman. Hisob-kitob qilish uchun pastdagi tugmani bosing.",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == '🧮 Kalkulyatorni ochish')
def open_calculator(message):
    markup = types.InlineKeyboardMarkup(row_width=4)
    markup.add(
        types.InlineKeyboardButton('C', callback_data='clear'),
        types.InlineKeyboardButton('(', callback_data='('),
        types.InlineKeyboardButton(')', callback_data=')'),
        types.InlineKeyboardButton('/', callback_data='/'),
        types.InlineKeyboardButton('7', callback_data='7'),
        types.InlineKeyboardButton('8', callback_data='8'),
        types.InlineKeyboardButton('9', callback_data='9'),
        types.InlineKeyboardButton('*', callback_data='*'),
        types.InlineKeyboardButton('4', callback_data='4'),
        types.InlineKeyboardButton('5', callback_data='5'),
        types.InlineKeyboardButton('6', callback_data='6'),
        types.InlineKeyboardButton('-', callback_data='-'),
        types.InlineKeyboardButton('1', callback_data='1'),
        types.InlineKeyboardButton('2', callback_data='2'),
        types.InlineKeyboardButton('3', callback_data='3'),
        types.InlineKeyboardButton('+', callback_data='+'),
        types.InlineKeyboardButton('0', callback_data='0'),
        types.InlineKeyboardButton('.', callback_data='.'),
        types.InlineKeyboardButton('=', callback_data='=')
    )
    users_data[message.chat.id] = ""
    bot.send_message(message.chat.id, "Natija: 0", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = call.message.chat.id
    if chat_id not in users_data:
        users_data[chat_id] = ""
    
    current_expr = users_data[chat_id]
    action = call.data
    
    if action == 'clear':
        current_expr = ""
    elif action == '=':
        try:
            # Xavfsiz hisoblash uchun faqat ruxsat etilgan belgilar
            allowed_chars = "0123456789+-*/()."
            if all(c in allowed_chars for c in current_expr):
                result = str(eval(current_expr))
                current_expr = result
            else:
                current_expr = "Xato"
        except Exception:
            current_expr = "Xato"
    else:
        if current_expr == "Xato":
            current_expr = ""
        current_expr += action
        
    users_data[chat_id] = current_expr
    display_text = f"Natija: {current_expr}" if current_expr else "Natija: 0"
    
    try:
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=call.message.message_id,
            text=display_text,
            reply_markup=call.message.reply_markup
        )
    except Exception:
        pass

if __name__ == '__main__':
    print("Bot ishga tushdi...")
    bot.infinity_polling()
