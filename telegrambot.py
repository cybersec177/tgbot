from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import yt_dlp, os

TOKEN = "token"

bot = Bot(TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Привет, Отправь ссылку из Instagram/YouTube")
        
        
@dp.message_handler()
async def d(msg: types.Message):
    url = msg.text
    await msg.reply("Загрузка...")

    ydl = {
        "format": "mp4",
        "outtmpl": "v.mp4",
        "quiet": True,
        "extractor_args": {
            "tiktok": {
                "api_hostname": "api16-normal-c-useast1a.tiktokv.com",
                "app_name": "musical_ly",
                "app_version": "35.1.3"
            }
        } 
    }

    try:
        with yt_dlp.YoutubeDL(ydl) as y:
            y.download([url])
        
        if os.path.getsize("v.mp4") > 50 * 1024 * 1024:
            await msg.reply("Видео должно быть до 50MB")
        else:
            await msg.reply_video(open("v.mp4", "rb"))

        os.remove("v.mp4")
    
    except Exception:
        await msg.reply("Не удалось загрузить")

executor.start_polling(dp)