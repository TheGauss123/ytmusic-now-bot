import requests
from telegram import Bot, Update
from telegram.ext import CommandHandler, ApplicationBuilder

# ---- CONFIG ----
LASTFM_USER = "thegauss123"
API_KEY = "cd4e2d4178e63669daafe6189e4ab9d9"
TELEGRAM_TOKEN = "8280418552:AAGak3ZVgG9TTfZa7FqA5QoCMSDUFp3Y9mw"

# ---- LOGIC ----
def get_now_playing():
    url = f"https://ws.audioscrobbler.com/2.0/?method=user.getrecenttracks&user={LASTFM_USER}&api_key={API_KEY}&format=json"
    data = requests.get(url).json()
    track = data['recenttracks']['track'][0]

    artist = track['artist']['#text']
    title = track['name']
    nowplaying = '@attr' in track and 'nowplaying' in track['@attr']
    link = track['url']

    status = "🎧 *Now Playing:*" if nowplaying else "🎵 *Last Played:*"
    return f"{status}\n*{title}* — _{artist}_\n🔗 [Open in Last.fm]({link})"

async def song(update: Update, context):
    msg = get_now_playing()
    await context.bot.send_message(chat_id=update.effective_chat.id, text=msg, parse_mode='Markdown')

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("song", song))

print("✅ Bot is running... Type /song in Telegram.")
app.run_polling()
