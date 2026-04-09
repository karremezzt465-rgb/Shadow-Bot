import telebot
from telebot import types

token = '8404834001:AAFXToaeVA29EWKomSktwYJT9-P-pnMZSrw'
bot = telebot.TeleBot(token)

# --- الإعدادات المعتمدة ---
ADMIN_ID = 8070596324  
ACTIVATION_CODE = "SHADOW King"
users = set()

def start_markup():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🎯 الماجيك والضرب", callback_data='cat_magic'),
        types.InlineKeyboardButton("🛡️ الحماية والضرر", callback_data='cat_damage'),
        types.InlineKeyboardButton("🎭 قسم السكنات", callback_data='cat_skins'),
        types.InlineKeyboardButton("🏅 نصائح VIP", callback_data='cat_vip')
    )
    return markup

@bot.message_handler(commands=['start'])
def start(m):
    users.add(m.chat.id)
    bot.send_message(m.chat.id, "🔐 **Shadow VIP Store**\n\nمن فضلكِ أدخلي كود التفعيل للوصول:")

@bot.message_handler(func=lambda m: True)
def handle_text(m):
    # لوحة التحكم باسم SHADOW
    if m.text == "ادمن" or m.text == "admin":
        if m.from_user.id == ADMIN_ID:
            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton(f"👥 عدد المشتركين: {len(users)}", callback_data='stats'))
            bot.send_message(m.chat.id, "🛠️ **Welcome SHADOW.. Control Panel is Ready:**", reply_markup=markup)
        else:
            bot.send_message(m.chat.id, "❌ Access Denied.")
    
    elif m.text == ACTIVATION_CODE:
        bot.send_message(m.chat.id, "✅ Access Granted! Welcome SHADOW:", reply_markup=start_markup())
    else:
        bot.send_message(m.chat.id, "⚠️ Wrong Code.")

@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    chat_id = call.message.chat.id
    msg_id = call.message.message_id
    if call.data == 'stats':
        bot.answer_callback_query(call.id, f"Users: {len(users)}")
    elif call.data == 'back':
        bot.edit_message_text("👑 **Shadow VIP Store**", chat_id, msg_id, reply_markup=start_markup())
    # ... باقي الملفات كما هي ...

print("✅ التحديث الجديد باسم SHADOW جاهز!")
bot.infinity_polling()
