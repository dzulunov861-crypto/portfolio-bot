import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

bot = Bot(token=TOKEN)
dp = Dispatcher()

WELCOME_UZ = """👋 Salom! <b>Diyorbek Zulunov</b>ning shaxsiy botiga xush kelibsiz!

🎓 Ingliz tili o'qituvchisi
🌐 O'zbek ↔ Ingliz tarjimon

Quyidagi bo'limlardan birini tanlang 👇"""

WELCOME_EN = """👋 Welcome to <b>Diyorbek Zulunov</b>'s personal bot!

🎓 English Language Teacher
🌐 Uzbek ↔ English Translator

Please choose a section below 👇"""

ABOUT_UZ = """👨‍💼 <b>Men haqimda</b>

🇺🇿 Ism: <b>Diyorbek Zulunov</b>
📚 Kasb: Ingliz tili o'qituvchisi & Tarjimon
⭐ Tajriba: 5+ yil

✅ O'zbek → Ingliz tarjima
✅ Ingliz → O'zbek tarjima
✅ Ingliz tili darslari (boshlang'ich daraja)
✅ Grammatika va so'zlashuv mashqlari
✅ Yozma va og'zaki tarjima

📞 Bog'lanish: +998 93 867 79 70"""

ABOUT_EN = """👨‍💼 <b>About Me</b>

🇺🇿 Name: <b>Diyorbek Zulunov</b>
📚 Profession: English Teacher & Translator
⭐ Experience: 5+ years

✅ Uzbek → English translation
✅ English → Uzbek translation
✅ English lessons (elementary level)
✅ Grammar and conversation practice
✅ Written and oral translation

📞 Contact: +998 93 867 79 70"""

SERVICES_UZ = """🛠 <b>Xizmatlar va narxlar</b>

━━━━━━━━━━━━━━━
📖 <b>Tarjimonlik xizmati:</b>
• 1 sahifa — <b>3$</b>
• 1 soat — <b>10$</b>
• Katta hajm — kelishiladi

━━━━━━━━━━━━━━━
🎓 <b>Ingliz tili darslari:</b>
• Boshlang'ich daraja — <b>100,000 so'm/dars</b>
• Daraja oshgan sari narx oshadi
• Online va offline darslar mavjud

━━━━━━━━━━━━━━━
📦 Katta loyihalar uchun chegirma bor!"""

SERVICES_EN = """🛠 <b>Services & Prices</b>

━━━━━━━━━━━━━━━
📖 <b>Translation:</b>
• 1 page — <b>$3</b>
• 1 hour — <b>$10</b>
• Large volume — negotiable

━━━━━━━━━━━━━━━
🎓 <b>English Lessons:</b>
• Elementary level — <b>100,000 UZS/lesson</b>
• Price increases with level
• Online and offline available

━━━━━━━━━━━━━━━
📦 Discounts for large projects!"""

CONTACT_UZ = """📞 <b>Bog'lanish</b>

📱 Telefon: <b>+998 93 867 79 70</b>
💬 Telegram: @dzulunov861
⏰ Ish vaqti: 09:00 — 21:00 (har kuni)

✉️ Xabar yuboring, 30 daqiqa ichida javob beraman!"""

CONTACT_EN = """📞 <b>Contact</b>

📱 Phone: <b>+998 93 867 79 70</b>
💬 Telegram: @dzulunov861
⏰ Working hours: 09:00 — 21:00 (daily)

✉️ Send a message, I reply within 30 minutes!"""

ORDER_UZ = """📝 <b>Buyurtma berish</b>

Quyidagi ma'lumotlarni yozing:

1️⃣ Xizmat turi (tarjima / dars)
2️⃣ Hajm (necha sahifa / necha soat)
3️⃣ Muddati (qachon kerak)
4️⃣ Telefon raqamingiz

⬇️ Xabaringizni yuboring — Diyorbek tez bog'lanadi!"""

ORDER_EN = """📝 <b>Place an Order</b>

Please write the following:

1️⃣ Service type (translation / lesson)
2️⃣ Volume (pages / hours)
3️⃣ Deadline (when you need it)
4️⃣ Your phone number

⬇️ Send your message — Diyorbek will contact you soon!"""


def main_kb_uz():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👨‍💼 Men haqimda", callback_data="about_uz"),
         InlineKeyboardButton(text="🛠 Xizmatlar", callback_data="services_uz")],
        [InlineKeyboardButton(text="📝 Buyurtma", callback_data="order_uz"),
         InlineKeyboardButton(text="📞 Bog'lanish", callback_data="contact_uz")],
        [InlineKeyboardButton(text="🇬🇧 Switch to English", callback_data="lang_en")],
    ])

def main_kb_en():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👨‍💼 About Me", callback_data="about_en"),
         InlineKeyboardButton(text="🛠 Services", callback_data="services_en")],
        [InlineKeyboardButton(text="📝 Order", callback_data="order_en"),
         InlineKeyboardButton(text="📞 Contact", callback_data="contact_en")],
        [InlineKeyboardButton(text="🇺🇿 O'zbekchaga o'tish", callback_data="lang_uz")],
    ])

def back_uz():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_uz")]
    ])

def back_en():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Back", callback_data="back_en")]
    ])


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(WELCOME_UZ, reply_markup=main_kb_uz(), parse_mode="HTML")


@dp.message()
async def handle_message(message: Message):
    uid = message.from_user.id
    if uid == OWNER_ID:
        return
    if OWNER_ID:
        name = message.from_user.full_name
        username = f"@{message.from_user.username}" if message.from_user.username else "yoq"
        try:
            await bot.send_message(
                OWNER_ID,
                f"🔔 <b>Yangi xabar!</b>\n\n"
                f"👤 {name} ({username})\n"
                f"🆔 <code>{uid}</code>\n\n"
                f"📩 {message.text}",
                parse_mode="HTML"
            )
        except Exception:
            pass
    await message.answer(
        "✅ Xabaringiz qabul qilindi!\n"
        "Diyorbek tez orada bog'lanadi. ⏰\n\n"
        "✅ Your message received!\n"
        "Diyorbek will contact you soon. ⏰"
    )


@dp.callback_query()
async def handle_cb(call: CallbackQuery):
    d = call.data
    mapping = {
        "about_uz": (ABOUT_UZ, back_uz()),
        "about_en": (ABOUT_EN, back_en()),
        "services_uz": (SERVICES_UZ, back_uz()),
        "services_en": (SERVICES_EN, back_en()),
        "contact_uz": (CONTACT_UZ, back_uz()),
        "contact_en": (CONTACT_EN, back_en()),
        "order_uz": (ORDER_UZ, back_uz()),
        "order_en": (ORDER_EN, back_en()),
        "lang_en": (WELCOME_EN, main_kb_en()),
        "lang_uz": (WELCOME_UZ, main_kb_uz()),
        "back_uz": (WELCOME_UZ, main_kb_uz()),
        "back_en": (WELCOME_EN, main_kb_en()),
    }
    if d in mapping:
        text, kb = mapping[d]
        await call.message.edit_text(text, reply_markup=kb, parse_mode="HTML")
    await call.answer()


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
