import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
API_TOKEN = '8788576382:AAFrFlZC8aye5JfKotvc6i9liM_70fFEWM8'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()
@dp.message(Command("start"))
async def start(message: types.Message):
    builder = InlineKeyboardBuilder()
    builder.row(
        types.InlineKeyboardButton(text="PSG", callback_data="PSG"),
        types.InlineKeyboardButton(text="Arsenal", callback_data="Arsenal"),
    )
    await message.answer("Финал Лиги Чемпионов 25/26 выиграет?", reply_markup=builder.as_markup())

@dp.callback_query(F.data == "PSG")
async def psg(callback_query: types.CallbackQuery):
    await callback_query.message.answer("2-ой Требл подряд")
    types.InlineKeyboardButton(text="ПСЖ решается на то чтобы пройти сезон без поражений во всех турнирах", callback_data="PSG 26/27 W"),
    types.InlineKeyboardButton(text="Арсенал увольняет Артету", callback_data="Arsenal 26/27 T"),
    await message.answer(text= "Что выбирешь")
    await callback_query.answer()

@dp.callback_query(F.data == "Arsenal")
async def arsenal(callback_query: types.CallbackQuery):
    await callback_query.message.answer("1-ая Лига Чемпионов")
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="ПСЖ потратит 200 Миллионов летом", callback_data="PSG 26/27 T"),
        types.InlineKeyboardButton(text="Арсенал отдаст всю власть Артете", callback_data="Arsenal 26/27 W"),
    )
    await callback_query.answer()


@dp.message()
async def echo(message: types.Message):
    await message.answer(message.text)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())