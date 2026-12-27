
import os
from rubka import Robot, Message, InlineBuilder

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("توکن پیدا نشد!")

bot = Robot(token=TOKEN)

# ساخت دکمه‌های شیشه‌ای
keypad = (
    InlineBuilder()
    .row(
        InlineBuilder().button_simple("request", "🎮 درخواست بازی"),
        InlineBuilder().button_simple("help", "📖 راهنما")
    )
    .row(
        InlineBuilder().button_simple("about", "ℹ️ درباره ما")
    )
    .build()
)

# پیام شروع
@bot.on_message(commands=["start"])
async def start_handler(bot: Robot, message: Message):
    await message.reply(
        "🎮 به ربات Vex Game خوش اومدی!\n"
        "یکی از گزینه‌های زیر رو انتخاب کن:",
        inline_keypad=keypad
    )

# پاسخ به دکمه‌ها
@bot.on_callback()
async def callback_handler(bot: Robot, message: Message):
    data = message.aux_data.button_id

    if data == "request":
        await message.reply(
            "🎮 لطفاً بازی موردنظرتان را توضیح دهید.\n"
            "ایده، داستان و ویژگی‌های بازی را بنویسید."
        )

    elif data == "help":
        await message.reply(
            "📖 راهنمای ربات Vex Game\n"
            "اینجا می‌تونی ایده‌های خودت رو برای ساخت بازی‌های جدید ارسال کنی.\n"
            "از منوی اصلی گزینه موردنظرت رو انتخاب کن."
        )

    elif data == "about":
        await message.reply(
            "🎮 به Vex Game خوش اومدی!\n"
            "ما اینجا فقط درباره بازی‌ها حرف نمی‌زنیم؛ "
            "دنیای بازی‌ها رو می‌سازیم! 🚀\n"
            "🧐 بازی‌هامون رو بهتون نشون می‌دیم.\n"
            "🧑🏼‍🔧 بازی دلخواهتون رو براتون می‌سازیم.\n"
            "📃 بازی‌های جذاب رو معرفی می‌کنیم.\n"
            "❤️ بازی‌های خاطره‌انگیزتون رو دوباره پیدا می‌کنیم."
        )

bot.run()
