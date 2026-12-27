from rubka import Robot, Message

bot = Robot(token="توکن_ربات")

@bot.on_message(commands=["start"])
async def start_handler(bot: Robot, message: Message):
    await message.reply("🎮 به ربات Vex Game خوش اومدی!")

bot.run()
