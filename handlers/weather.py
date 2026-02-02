from aiogram import Router, types
from aiogram.filters import Command
from services.weather_api import WeatherAPI

router = Router()

@router.message(Command("weather"))
async def cmd_weather(message: types.Message):
    args = message.text.split(maxsplit=1)
    city = args[1] if len(args) > 1 else None

    await message.bot.send_chat_action(message.chat.id, "typing")

    data = await WeatherAPI.get_weather(city)
    reply_text = WeatherAPI.parse_weather_data(data)
    await message.reply(reply_text, parse_mode="Markdown")


@router.message()
async def handle_city_name(message: types.Message):
    if message.text and not message.text.startswith('/'):
        await message.bot.send_chat_action(message.chat.id, "typing")

        data = await WeatherAPI.get_weather(message.text.strip())
        reply_text = WeatherAPI.parse_weather_data(data)
        await message.reply(reply_text, parse_mode="Markdown")