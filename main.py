import os
from rubka import Robot, Message

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("توکن در تنظیمات گیت‌هاب پیدا نشد!")

bot = Robot(token=TOKEN)

@bot.on_message(commands=["start"])
async def start_handler(bot: Robot, message: Message):
    await message.reply("🎮 به ربات Vex Game خوش اومدی!")

bot.run()
