from rubpy import Client, filters

bot = Client("VexGame")

@bot.on_message(filters.private)
async def main(message):
    await message.reply("🎮 به ربات Vex Game خوش اومدی!")

bot.run()
