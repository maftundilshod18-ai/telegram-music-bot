import telebot
import subprocess
import os
TOKEN = "8485825157:AAHrwuq5tQfmuJeHkuWHAq5qDmFw4YH"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['video'])
def handle_video(message):
    bot.reply_to(message, "🎵 Видео қабул шуд, мусиқиро меёбам...")

    file_info = bot.get_file(message.video.file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    with open("video.mp4", 'wb') as f:
        f.write(downloaded_file)

    # Shazam CLI (мисол)
    try:
        result = subprocess.check_output(["shazam", "video.mp4"], text=True)
        bot.send_message(message.chat.id, f"🎶 Номи мусиқӣ:\n{result}")
    except:
        bot.send_message(message.chat.id, "❌ Мусиқӣ ёфт нашуд")

    os.remove("video.mp4")

bot.polling()
