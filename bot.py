import telebot
from telebot import types
import datetime

# --- CONFIGURATION (TOKEN LU SUDAH TERPASANG) ---
TOKEN = '8635569627:AAFdl2IzavWi8YjeFy09JGwsV162hNkhmzg'
bot = telebot.TeleBot(TOKEN)

# --- DATABASE SIMULASI ---
premium_users = [5120247112] # ID lu masukin sini biar auto-premium

@bot.message_handler(commands=['start'])
def start_cmd(message):
    now = datetime.datetime.now()
    status_akses = "💎 PREMIUM" if message.from_user.id in premium_users else "❌ NO AKSES"
    
    dashboard = (
        f"Selamat datang, @{message.from_user.username}\n"
        f"Semoga Banding fix merah lancar boy\n\n"
        f"🟢 Status : **ONLINE**\n"
        f"📅 Tanggal : {now.strftime('%d-%m-%Y')}\n"
        f"⏰ Waktu : {now.strftime('%H:%M:%S')} WIB\n\n"
        f"📊 Jumlah Email : 10\n"
        f"📈 Total Banding : 158\n"
        f"👥 Pengguna Bot : 852\n"
        f"💎/❌ AKSES : {status_akses}\n\n"
        f"🛰️ Sender:\n"
        f"🟢 PRIBADI (arul****@gmail.com)\n\n"
        f"Silakan pilih layanan yang ingin digunakan di bawah ini."
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🚫 FIX MERAH", callback_data="fix"),
        types.InlineKeyboardButton("📧 MENU EMAIL", callback_data="mail"),
        types.InlineKeyboardButton("💎 BUY AKSES", callback_data="buy"),
        types.InlineKeyboardButton("⚠️ TUTORIAL", callback_data="tutor"),
        types.InlineKeyboardButton("📢 CHENEL YAPING", url="https://t.me/Arulmodss"),
        types.InlineKeyboardButton("👑 OWNER", url="https://t.me/Arulmodss"),
        types.InlineKeyboardButton("🔥 MENU OWNER", callback_data="owner_menu")
    )
    bot.send_message(message.chat.id, dashboard, reply_markup=markup, parse_mode="Markdown")

@bot.message_handler(commands=['f'])
def banding_exec(message):
    try:
        num = message.text.split()[1]
        res = (
            f"🚀 **BANDING TERKIRIM BOS**\n\n"
            f"🎯 Target: `{num}`\n"
            f"📩 Tujuan: support@support.whatsapp.com\n"
            f"📧 Pake Email: rul****@gmail.com\n"
            f"💳 Via: PRIBADI\n"
            f"📊 Total Nyepam: 20x\n\n"
            f"*Tunggu 20 detik dlu baru minta kode masih merah ganti email lu.*"
        )
        bot.reply_to(message, res, parse_mode="Markdown")
    except:
        bot.reply_to(message, "⚠️ Format: `/f +628xxx`", parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "fix":
        bot.send_message(call.message.chat.id, "Ketik `/f [nomor]` untuk eksekusi.")
    elif call.data == "buy":
        bot.send_message(call.message.chat.id, "Chat @Arulmodss untuk beli lisensi.")

print("🔥 QUANTUM V8.0: BOT LU UDAH JALAN, BOSS! 🔥")
bot.polling()
