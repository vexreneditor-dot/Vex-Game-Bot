
import os
from rubka import Robot, Message
from rubka.button import InlineBuilder

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

if not TOKEN:
    raise ValueError("توکن ربات پیدا نشد!")

bot = Robot(token=TOKEN)

# وضعیت درخواست کاربران
requests = {}

# دکمه‌های شیشه‌ای
builder = InlineBuilder()

keypad = (
    builder
    .row(
        builder.button_simple("request", "🎮 درخواست بازی"),
        builder.button_simple("help", "📖 راهنما")
    )
    .row(
        builder.button_simple("about", "ℹ️ درباره ما")
    )
    .build()
)

# شروع ربات
@bot.on_message(commands=["start"])
async def start_handler(bot: Robot, message: Message):
    await message.reply(
        "🎮 به ربات Vex Game خوش اومدی!\n"
        "یکی از گزینه‌های زیر رو انتخاب کن:",
        inline_keypad=keypad
    )

# نمایش شناسه کاربر
@bot.on_message(commands=["id"])
async def id_handler(bot: Robot, message: Message):
    await message.reply(
        f"شناسه عددی شما:\n{message.sender_id}"
    )

# مدیریت دکمه‌ها
@bot.on_callback()
async def callback_handler(bot: Robot, message: Message):
    data = message.aux_data.button_id
    user_id = str(message.sender_id)

    if data == "request":
        requests[user_id] = {
            "stage": "text",
            "description": ""
        }

        await message.reply(
            "🎮 لطفاً بازی موردنظرتان را توضیح دهید.\n"
            "ایده، داستان و ویژگی‌های بازی را بنویسید.\n"
            "بعد از آن می‌توانید تصاویر شخصیت‌ها را ارسال کنید."
        )

    elif data == "help":
        await message.reply(
            "📖 راهنمای ربات Vex Game\n\n"
            "🎮 درخواست بازی: ایده و داستان بازی خود را ارسال کنید.\n"
            "📢 اخبار بازی‌ها در کانال ما منتشر می‌شوند.\n"
            "برای استفاده از ربات، گزینه موردنظرتان را انتخاب کنید."
        )

    elif data == "about":
        await message.reply(
            "🎮 به Vex Game خوش اومدی!\n\n"
            "ما اینجا فقط درباره بازی‌ها حرف نمی‌زنیم؛ "
            "دنیای بازی‌ها رو می‌سازیم! 🚀\n\n"
            "🧐 بازی‌هامون رو بهتون نشون می‌دیم.\n"
            "🧑🏼‍🔧 بازی دلخواهتون رو براتون می‌سازیم.\n"
            "📃 بازی‌های جذاب رو معرفی می‌کنیم.\n"
            "❤️ بازی‌های خاطره‌انگیزتون رو دوباره پیدا می‌کنیم."
        )

# دریافت توضیحات و تصاویر
@bot.on_message()
async def collect_request(bot: Robot, message: Message):
    user_id = str(message.sender_id)
    text = (message.text or "").strip()

    if text == "/start" or text == "/id":
        return

    if user_id not in requests:
        return

    request = requests[user_id]

    # مرحله دریافت توضیحات
    if request["stage"] == "text":
        if not text:
            await message.reply(
                "لطفاً اول توضیحات بازی را به صورت متن بفرست."
            )
            return

        request["description"] = text
        request["stage"] = "photos"

        try:
            name = await message.author_name
        except Exception:
            name = "نامشخص"

        request["name"] = name

        if ADMIN_ID:
            await bot.send_message(
                chat_id=ADMIN_ID,
                text=(
                    "🎮 درخواست بازی جدید\n\n"
                    f"👤 نام درخواست‌دهنده: {name}\n"
                    f"🆔 شناسه: {user_id}\n\n"
                    f"📝 توضیحات بازی:\n{text}"
                )
            )

        await message.reply(
            "✅ توضیحات دریافت شد!\n\n"
            "حالا تصاویر شخصیت‌های بازی را ارسال کن.\n"
            "اگر تصویری نداری، بنویس /تمام\n"
            "بعد از ارسال همه تصاویر هم /تمام را بفرست."
        )
        return

    # مرحله دریافت تصاویر
    if request["stage"] == "photos":

        if text == "/تمام":
            if not ADMIN_ID:
                await message.reply(
                    "شناسه سازنده هنوز تنظیم نشده است."
                )
                return

            del requests[user_id]

            await message.reply(
                "✅ درخواست شما با موفقیت برای سازنده ارسال شد!\n"
                "ممنون از مشارکت شما در ساخت بازی‌های جدید Vex Game. 🎮"
            )
            return

        if getattr(message, "is_photo", False):
            if not ADMIN_ID:
                await message.reply(
                    "شناسه سازنده هنوز تنظیم نشده است."
                )
                return

            await message.copy_message(
                to_chat_id=ADMIN_ID
            )

            await message.reply(
                "📸 تصویر دریافت شد! اگر تصویر دیگری داری بفرست؛ "
                "در غیر این صورت /تمام را ارسال کن."
            )
            return

        await message.reply(
            "لطفاً تصویر شخصیت‌ها را بفرست یا /تمام را بنویس."
        )

bot.run()
