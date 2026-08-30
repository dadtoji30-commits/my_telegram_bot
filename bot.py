import os
import asyncio
import random
from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# ⚠️ TELEGRAM USER ID
ADMIN_ID = 6644658064

active_chats = {}
user_games = {}
custom_loops = {}

# Dummy Web Server to fix Render Port Timeout Issue
class DummyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"Bot is running 24/7 live!")

def run_web_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), DummyServer)
    server.serve_forever()

# Start background web server thread
Thread(target=run_web_server, daemon=True).start()

# 100+ Friendly Messages List
FRIENDLY_MESSAGES = [
    "Aur bhai! Kya chal raha hai?", "Arre Sun, ek baat bata... bored to nahi ho raha na?",
    "Bhai thoda rest bhi kar le, kitna phone chalayega! 😂", "Bata na yar, aaj kya special kiya?",
    "Bhai chai wai peeli ya bas screen hi dekh raha hai?", "Kuch mazedar sunao yaar!",
    "Mai toh yahi hoon, tu bata kya scene hai?", "Ek number bhai! Sab badhiya chal raha na?",
    "Arre bhai, tu sach me best hai!", "Aaj ka din kaisa raha tera?",
    "Bhai thoda Instagram kam chalaya kar 😜", "Kaam-dhandha kaisa chal raha hai?",
    "Bhai ek joke sunau kya?", "Abey kahan gayab ho gaya?",
    "Suno ji, kya kar rahe ho?", "Bhai free ho toh game khele kya?",
    "Zindagi me Tension nahi lene ka, chill maarne ka!", "Kya bolti public?",
    "Bhai mummy se daant toh nahi padi aaj?", "Lagta hai aaj mood mast hai tera!",
    "Bhai chal kahin ghoomne chalte hain (virtually) 🚗", "Neeche game khelne ka option bhi hai try kar!",
    "Abey padhai/kaam kab karega? 😂", "Tu tension mat le, mai hoon na tere sath!",
    "Bhai fast-food khane ka mann kar raha hai 🍕", "Waise tera favorite superhero kaun sa hai?",
    "Acha ek baat bol... pubg/cod khelega?", "Tera bhai hamesha online milega!",
    "Are waah! Tu kitna smart hai re 😎", "Bhai raath ko jaldi soya kar!",
    "Aaj weather kaisa hai tere wahan?", "Kuch achha song suggest kar na bhai!",
    "Bhai kitne reply karega mere ek message par? 😂", "Bhai tu bohot mehnati hai sach me!",
    "Sun na... ek secret bataoon?", "Bhai series kaun si dekh raha hai aajkal?",
    "Bhai battery full charge hai na phone ki?", "Aaj kya khaya lunch me?",
    "Kuch der break lele laptop/phone se, aankhein dukh jayengi!", "Bhai coding seekh raha hai kya?",
    "Tujhe pata hai, tu mera best friend hai! ❤️", "Chalo thoda timepass karte hain!",
    "Bhai reels dekhna band kar ab 😜", "Ek baat boloon? Tu rocking hai!",
    "Mast mahol hai bhai!", "Arre tu toh hero lag raha hai aaj 🔥",
    "Bhai koi acchi movie batade weekend ke liye!", "Kya scene, plan kya hai aaj shaam ka?",
    "Bhai ek baat bata... gussa kyun hota hai jaldi?", "Chill karo, mast raho!",
    "Bhai tera birthday kab aata hai?", "Sab badhiya na ghar par?",
    "Bro, standard high rakha kar hamesha!", "Sun, thoda paani pee le pehle 🥛",
    "Bhai aaj tune kitne ghante phone chalaya?", "Are baap re! Tu abhi tak jaag raha hai?",
    "Sahi hai boss, lagge raho!", "Bhai motivational quotes sunau kya?",
    "Tu champion hai bhai! 😎", "Thoda muskura bhi diya kar kabhi!",
    "Bhai Spotify ka playlist share kar na!", "Bhai tu billionaire kab ban raha hai?",
    "Dost ho toh tere jaisa, baaki sab moh-maya hai!", "Bhai Netflix account hai kya? 😂",
    "Bhai game /game command se shuru kar sakta hai!", "Mast chill vibe hai aaj!",
    "Sun bhai, dream car kaunsi hai teri?", "Arre waah, kya baat hai!",
    "Bhai 5 star rating banti hai apne bot ke liye ⭐", "Bhai tu great hai!",
    "Boring day ko exciting banate hain!", "Bas kar bhai, kitne message karwayega 😂",
    "Chal chal aage badh!", "Bhai sach boloon toh tu mast insaan hai!",
    "Ghar pe sab kaise hain bhai?", "Kaam me busy tha kya?",
    "Sun bhai, ek sher sunau?", "Bhai chai > coffee... Tera kya bolna hai?",
    "Are waah mere sher!", "Bot hu par dil se dost hu tera ❤️",
    "Bhai crypto me invest kiya kya? 😜", "Bhai party kab de raha hai?",
    "Sun bhai, ghoomne kahan jana hai?", "Everything will be alright bhai!",
    "Bhai tu single hai ya committed? 😏", "Chal ek quick game ho jaye!",
    "Ajj thoda walk par bhi chale jaa!", "Bhai dosto ko bhi mera link bhej na!",
    "Mast lag raha hai aaj tera DP!", "Bhai internet chalu hai na tera?",
    "Stay positive, stay strong bhai! 💪", "Mai toh hamesha yahin hoon tere liye!",
    "Bhai late night tak mat jaaga kar!", "Ek aur message hazir hai!",
    "Bas bhai ab rest kar le thoda 😁"
]

def is_admin(user_id):
    return user_id == ADMIN_ID

# Start Command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Yo bhai! 👋 Tera Personal Bot Ready Hai.\n\n"
        "👑 **Owner Commands:**\n"
        "👉 `/loop <message>` - Fast continuous loop message (1 sec)\n"
        "👉 `/ordertostopspam` - Spam/Loop rokne ke liye 🛑\n\n"
        "🎮 **Friend & Game Commands:**\n"
        "👉 `/start_chat` - Fast random dost baatein (2 sec)\n"
        "👉 `/game` - Games (Rock Paper Scissors & Guessing)"
    )

# 👑 FAST CUSTOM LOOP (1 SEC DELAY)
async def custom_loop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id

    if not is_admin(user_id):
        await update.message.reply_text("⛔ **Access Denied!** Ye command sirf Owner ke liye hai!")
        return

    if not context.args:
        await update.message.reply_text("⚠️ Message bhi likho bhai!\nExample: `/loop Tu mera sabse achha dost hai`")
        return

    custom_text = " ".join(context.args)
    custom_loops[chat_id] = True

    await update.message.reply_text(f"🚀 **Fast Loop Started!**\nRokne ke liye `/ordertostopspam` bhej.")

    while custom_loops.get(chat_id, False):
        await context.bot.send_message(chat_id=chat_id, text=custom_text)
        await asyncio.sleep(1)  # FAST 1 SECOND SPEED

# 👑 NEW UNIQUE COMMAND TO STOP SPAM/LOOP
async def order_to_stop_spam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id

    if not is_admin(user_id):
        await update.message.reply_text("⛔ **Access Denied!**")
        return

    custom_loops[chat_id] = False
    active_chats[chat_id] = False
    await update.message.reply_text("🛑 **SPAM AND LOOPS INSTANTLY STOPPED!**")

# Friendly Auto Chat (2 SEC DELAY)
async def start_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if active_chats.get(chat_id, False):
        await update.message.reply_text("Bhai pehle se chat chalu hai! Rokne ke liye /ordertostopspam bhej.")
        return

    active_chats[chat_id] = True
    await update.message.reply_text("Done bhai! Fast mode me baatein shuru 🔥")

    while active_chats.get(chat_id, False):
        msg = random.choice(FRIENDLY_MESSAGES)
        await context.bot.send_message(chat_id=chat_id, text=msg)
        await asyncio.sleep(2)  # FAST 2 SECONDS SPEED

# Games Logic
async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🪨 Rock, 📄 Paper, ✂️ Scissors", callback_data='rps')],
        [InlineKeyboardButton("🎲 Number Guessing Game", callback_data='num_game')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Kaun sa game khelega bhai? Choose kar 👇", reply_markup=reply_markup)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'rps':
        keyboard = [
            [InlineKeyboardButton("🪨 Rock", callback_data='rps_rock'),
             InlineKeyboardButton("📄 Paper", callback_data='rps_paper'),
             InlineKeyboardButton("✂️ Scissors", callback_data='rps_scissors')]
        ]
        await query.edit_message_text("Rock, Paper, ya Scissors choose kar! 🎮", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data.startswith('rps_'):
        user_choice = query.data.split('_')[1]
        bot_choice = random.choice(['rock', 'paper', 'scissors'])
        
        if user_choice == bot_choice:
            result = "Tie ho gaya! 🤝"
        elif (user_choice == 'rock' and bot_choice == 'scissors') or \
             (user_choice == 'paper' and bot_choice == 'rock') or \
             (user_choice == 'scissors' and bot_choice == 'paper'):
            result = "Tu Jeet Gaya! 🎉🔥"
        else:
            result = "Tera Bhai Jeet Gaya! 😎"

        await query.edit_message_text(f"Tu: {user_choice.upper()}\nMai: {bot_choice.upper()}\n\n👉 **{result}**")

    elif query.data == 'num_game':
        secret_num = random.randint(1, 10)
        user_games[query.from_user.id] = secret_num
        await query.edit_message_text("Maine 1 se 10 ke beech number socha hai! Guess karke chat me bhej 🤔")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id in user_games:
        try:
            guess = int(update.message.text.strip())
            secret = user_games[user_id]
            if guess == secret:
                await update.message.reply_text(f"Ek number!! 🎉 Sahi guess kiya! Number {secret} tha! 🔥")
                del user_games[user_id]
            elif guess < secret:
                await update.message.reply_text("Thoda BADA number guess kar! ⬆️")
            else:
                await update.message.reply_text("Thoda CHHOTA number guess kar! ⬇️")
        except ValueError:
            pass

if __name__ == '__main__':
    BOT_TOKEN = os.environ.get("BOT_TOKEN")
    if not BOT_TOKEN:
        print("BOT_TOKEN Missing!")
        exit(1)

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("loop", custom_loop))
    app.add_handler(CommandHandler("ordertostopspam", order_to_stop_spam))
    app.add_handler(CommandHandler("start_chat", start_chat))
    app.add_handler(CommandHandler("game", game))
    app.add_handler(CallbackQueryHandler(button_click))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_text))

    print("Bot is running...")
    app.run_polling()
        await update.message.reply_text("⚠️ Message bhi likho bhai!\nExample: `/loop Tu mera sabse achha dost hai`")
        return

    custom_text = " ".join(context.args)
    custom_loops[chat_id] = True

    await update.message.reply_text(f"🚀 **Custom Loop Started!**\nMessage: \"{custom_text}\"\n\nRokne ke liye `/stop` bhej.")

    while custom_loops.get(chat_id, False):
        await context.bot.send_message(chat_id=chat_id, text=custom_text)
        await asyncio.sleep(5)

# 👑 STOP CUSTOM LOOP (ONLY ADMIN)
async def stop_custom_loop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id

    if not is_admin(user_id):
        await update.message.reply_text("⛔ **Access Denied!** Tum is loop ko stop nahi kar sakte!")
        return

    if custom_loops.get(chat_id, False):
        custom_loops[chat_id] = False
        await update.message.reply_text("🛑 **Custom Loop Stopped!**")
    else:
        await update.message.reply_text("Bhai koi custom loop chal hi nahi raha hai! 😅")

# Friendly 100+ Auto Chat
async def start_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if active_chats.get(chat_id, False):
        await update.message.reply_text("Bhai mai pehle se baatein kar raha hoon! Stop ke liye /stop_chat bhej.")
        return

    active_chats[chat_id] = True
    await update.message.reply_text("Done bhai! 100+ messages ki list me se baatein shuru 🔥")

    while active_chats.get(chat_id, False):
        msg = random.choice(FRIENDLY_MESSAGES)
        await context.bot.send_message(chat_id=chat_id, text=msg)
        await asyncio.sleep(6)

async def stop_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if active_chats.get(chat_id, False):
        active_chats[chat_id] = False
        await update.message.reply_text("Thik hai bhai! Break leta hoon. 👍")
    else:
        await update.message.reply_text("Bhai mai toh shant hi tha! 😅")

# Games Logic
async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🪨 Rock, 📄 Paper, ✂️ Scissors", callback_data='rps')],
        [InlineKeyboardButton("🎲 Number Guessing Game", callback_data='num_game')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Kaun sa game khelega bhai? Choose kar 👇", reply_markup=reply_markup)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'rps':
        keyboard = [
            [InlineKeyboardButton("🪨 Rock", callback_data='rps_rock'),
             InlineKeyboardButton("📄 Paper", callback_data='rps_paper'),
             InlineKeyboardButton("✂️ Scissors", callback_data='rps_scissors')]
        ]
        await query.edit_message_text("Rock, Paper, ya Scissors choose kar! 🎮", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data.startswith('rps_'):
        user_choice = query.data.split('_')[1]
        bot_choice = random.choice(['rock', 'paper', 'scissors'])
        
        if user_choice == bot_choice:
            result = "Tie ho gaya! 🤝"
        elif (user_choice == 'rock' and bot_choice == 'scissors') or \
             (user_choice == 'paper' and bot_choice == 'rock') or \
             (user_choice == 'scissors' and bot_choice == 'paper'):
            result = "Tu Jeet Gaya! 🎉🔥"
        else:
            result = "Tera Bhai Jeet Gaya! 😎"

        await query.edit_message_text(f"Tu: {user_choice.upper()}\nMai: {bot_choice.upper()}\n\n👉 **{result}**\n\nDobara khelne ke liye /game bhej!")

    elif query.data == 'num_game':
        secret_num = random.randint(1, 10)
        user_games[query.from_user.id] = secret_num
        await query.edit_message_text("Maine 1 se 10 ke beech number socha hai! Guess karke chat me bhej 🤔")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id in user_games:
        try:
            guess = int(update.message.text.strip())
            secret = user_games[user_id]
            if guess == secret:
                await update.message.reply_text(f"Ek number!! 🎉 Sahi guess kiya! Number {secret} tha! 🔥")
                del user_games[user_id]
            elif guess < secret:
                await update.message.reply_text("Thoda BADA number guess kar! ⬆️")
            else:
                await update.message.reply_text("Thoda CHHOTA number guess kar! ⬇️")
        except ValueError:
            pass

if __name__ == '__main__':
    BOT_TOKEN = os.environ.get("BOT_TOKEN")
    if not BOT_TOKEN:
        print("BOT_TOKEN Missing!")
        exit(1)

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("loop", custom_loop))
    app.add_handler(CommandHandler("stop", stop_custom_loop))
    app.add_handler(CommandHandler("start_chat", start_chat))
    app.add_handler(CommandHandler("stop_chat", stop_chat))
    app.add_handler(CommandHandler("game", game))
    app.add_handler(CallbackQueryHandler(button_click))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_text))

    print("Bot is running...")
    app.run_polling()
