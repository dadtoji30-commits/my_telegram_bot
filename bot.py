import os
import random
from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# ⚠️ TELEGRAM USER ID
ADMIN_ID = 6644658064

user_games = {}

# Dummy Web Server for Render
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

Thread(target=run_web_server, daemon=True).start()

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

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Yo bhai! Tera Personal Bot Ready Hai.\n\n"
        "👑 **Owner Commands:**\n"
        "👉 `/loop <message>` - Continuous loop message\n"
        "👉 `/ordertostopspam` - Spam/Loop rokne ke liye 🛑\n\n"
        "🎮 **Friend & Game Commands:**\n"
        "👉 `/start_chat` - Fast random dost baatein\n"
        "👉 `/game` - Games (Rock Paper Scissors & Guessing)"
    )

# Repeating Job Handlers (No while-loops to avoid freezes)
async def send_loop_msg(context: ContextTypes.DEFAULT_TYPE):
    job = context.job
    await context.bot.send_message(chat_id=job.chat_id, text=job.data)

async def send_chat_msg(context: ContextTypes.DEFAULT_TYPE):
    job = context.job
    msg = random.choice(FRIENDLY_MESSAGES)
    await context.bot.send_message(chat_id=job.chat_id, text=msg)

async def custom_loop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id

    if not is_admin(user_id):
        await update.message.reply_text("⛔ **Access Denied!**")
        return

    if not context.args:
        await update.message.reply_text("⚠️ Message bhi likho bhai!\nExample: `/loop Tu mera sabse achha dost hai`")
        return

    # Clear existing jobs
    current_jobs = context.job_queue.get_jobs_by_name(str(chat_id))
    for job in current_jobs:
        job.schedule_removal()

    custom_text = " ".join(context.args)
    context.job_queue.run_repeating(send_loop_msg, interval=2, first=0, chat_id=chat_id, data=custom_text, name=str(chat_id))
    await update.message.reply_text("🚀 **Continuous Loop Started!**\nRokne ke liye `/ordertostopspam` bhej.")

async def start_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    
    current_jobs = context.job_queue.get_jobs_by_name(str(chat_id))
    for job in current_jobs:
        job.schedule_removal()

    context.job_queue.run_repeating(send_chat_msg, interval=3, first=0, chat_id=chat_id, name=str(chat_id))
    await update.message.reply_text("Done bhai! Auto chat shuru 🔥")

async def order_to_stop_spam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id

    if not is_admin(user_id):
        await update.message.reply_text("⛔ **Access Denied!**")
        return

    current_jobs = context.job_queue.get_jobs_by_name(str(chat_id))
    for job in current_jobs:
        job.schedule_removal()

    await update.message.reply_text("🛑 **ALL LOOPS INSTANTLY STOPPED!**")

async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🪨 Rock, 📄 Paper, ✂️ Scissors", callback_data='rps')],
        [InlineKeyboardButton("🎲 Number Guessing Game", callback_data='num_game')]
    ]
    await update.message.reply_text("Kaun sa game khelega bhai? Choose kar 👇", reply_markup=InlineKeyboardMarkup(keyboard))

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
