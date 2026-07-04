# ВСТАВЬТЕ СВОЙ ТОКЕН И CHAT_ID
TOKEN="PASTE_BOT_TOKEN"
ADMIN_CHAT_ID=-1000000000000

import telebot
bot=telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def f(m):
    u=m.from_user
    username='@'+u.username if u.username else 'отсутствует'
    text=f"📩 Новое сообщение\n\n👤 {u.first_name}\n🔗 {username}\n🆔 {u.id}\n\n💬 {m.text}"
    bot.send_message(ADMIN_CHAT_ID,text)
    bot.reply_to(m,"Спасибо! Сообщение отправлено администраторам.")

bot.infinity_polling()
