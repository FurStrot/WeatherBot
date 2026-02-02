from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command("start"))
async def start_message(message: types.Message):
    await message.answer("Привет! Хочешь узнать погоду в своём городе?\n"
                         "Просто напиши мне свой город, и узнаешь, как там обстоят дела)\n\n"
                         "Также можешь использовать команду /weather (твой город)")