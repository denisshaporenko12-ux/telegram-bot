import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHANNEL_ID = os.environ.get("TELEGRAM_CHANNEL_ID", "-1003303183731")

if not TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable is not set")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(F.photo)
async def forward_photo(message: Message):
    photo = message.photo[-1].file_id
    username = message.from_user.username or message.from_user.first_name
    await bot.send_photo(
        chat_id=int(CHANNEL_ID),
        photo=photo,
        caption=f"Фото від @{username}"
    )
    await message.reply("Фото доставлено в канал 🚀")

@dp.message(F.text, F.text.startswith("/start"))
async def start_handler(message: Message):
    await message.reply("Привіт! Надішли мені фото, і я перешлю його в канал 📸")

async def main():
    logger.info("Starting bot...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
