import telebot
from telebot import types

# التوكن مالتك الجديد
TOKEN = '8673811723:AAEUUBs1iCP7mutCTP0xn_m6kjAQKpZhMiM'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    # إنشاء الأزرار
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton('قسم الألعاب 🎮')
    btn2 = types.KeyboardButton('حسابي 👤')
    btn3 = types.KeyboardButton('الدعم الفني 🛠️')
    
    markup.add(btn1, btn2, btn3)
    
    bot.reply_to(message, "أهلاً بك يا عمر! البوت شغال الآن على سيرفر Render. اختر من الأزرار أدناه:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text == 'قسم الألعاب 🎮':
        bot.send_message(message.chat.id, "قريباً سيتم إضافة أقسام PUBG!")
    elif message.text == 'حسابي 👤':
        bot.send_message(message.chat.id, f"اسمك: {message.from_user.first_name}\nأيديك: {message.from_user.id}")
    else:
        bot.reply_to(message, "تم استلام رسالتك بنجاح ✅")

print("--- البوت أونلاين وجاهز ---")
bot.polling()
