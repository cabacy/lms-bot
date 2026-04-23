from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import TG_TOKEN
from calendar_service import get_deadlines

bot = Bot(token=TG_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Привет! Я бот-напоминалка по LMS ГУАП.\n"
        "Отправь /deadlines, чтобы увидеть ближайшие задания и дедлайны."
    )

@dp.message(Command("deadlines"))
async def cmd_deadlines(message: types.Message):
    await message.answer("⏳ Загружаю данные из календаря...")
    try:
        deadlines = get_deadlines()
        if not deadlines:
            await message.answer("✅ Ближайших дедлайнов не найдено!")
            return

        text = "📅 **Ближайшие дедлайны:**\n\n"
        for item in deadlines:
            date_str = item["due"].strftime("%d.%m %H:%M")
            url_part = f"\n🔗 [Открыть задание]({item['url']})" if item["url"] else ""
            text += f"• `{date_str}` — {item['title']}{url_part}\n"

        await message.answer(
            text,
            parse_mode="Markdown",
            disable_web_page_preview=True
        )
    except Exception as e:
        await message.answer(f"❌ Ошибка при получении данных: {e}")

async def start_bot():
    await dp.start_polling(bot)