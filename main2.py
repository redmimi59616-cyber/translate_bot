import logging
import asyncio
from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart,Command,StateFilter
from aiogram.types import Message,CallbackQuery,InlineKeyboardMarkup,InlineKeyboardButton,ReplyKeyboardMarkup,KeyboardButton,ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from googletrans import Translator

class Translertor_bot(StatesGroup):
    til_1 = State()
    til_2 = State()
    gap  = State()


ADMIN = 1974568062
bot = Bot(token="8978901253:AAEUCA8eKhNtpHvVaIGUsXVYh0eNyyJd_MM")
dp = Dispatcher()
logging.basicConfig(level=logging.INFO)

foydalanuvhchilar ={}
menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Tarjima")]
],resize_keyboard=True)
def admin_keyboard(user_id):

    return InlineKeyboardMarkup(inline_keyboard=[
           [InlineKeyboardButton(text="Qabul",callback_data=f"accept:{user_id}"),InlineKeyboardButton(text="Rad",callback_data=f"reject:{user_id}")]
])
qaysi_til = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="O'zbekcha",callback_data="uz"),InlineKeyboardButton(text="Ruscha",callback_data="ru")],
    [InlineKeyboardButton(text="Inglizcha",callback_data="en"),InlineKeyboardButton(text="Fransuzcha",callback_data="fr")],
    [InlineKeyboardButton(text="Nemischa",callback_data="de"),InlineKeyboardButton(text="Italyancha",callback_data="it")],
    [InlineKeyboardButton(text="Ispancha",callback_data="es"),InlineKeyboardButton(text="Yaponcha",callback_data="ja")],
    [InlineKeyboardButton(text="Xitoycha",callback_data="zh"),InlineKeyboardButton(text="Koreyscha",callback_data="ko")]
    ])

@dp.message(CommandStart())
async def salom_handler(msg:Message):
    await msg.answer(f"Salom {msg.from_user.full_name}\nTarjimon botimizga hush kelibsiz",reply_markup=menu)
@dp.message(F.text =="Tarjima")
async def tarjima_handler(msg:Message, state:FSMContext):
    await msg.answer("Qaysi tildan qaysi tilga tarjima qilish kerak?",reply_markup=qaysi_til)
    await state.set_state(Translertor_bot.til_1)

@dp.callback_query(StateFilter(Translertor_bot.til_1))
async def first_languageeee(call:CallbackQuery,state:FSMContext):
    await state.update_data(til_1 = call.data)
    await call.message.answer("Qaysi tilga tarjima qilmoqchisiz?",reply_markup=qaysi_til)
    await state.set_state(Translertor_bot.til_2)


@dp.callback_query(StateFilter(Translertor_bot.til_2))
async def second_lenguage(call:CallbackQuery,state:FSMContext):
    await state.update_data(til_2 = call.data)
    await call.message.answer("Til tanlandi\nTarjima qilmoqchi bo'lgan gap/so'zingizni kiriting")
    await state.set_state(Translertor_bot.gap)
@dp.message(StateFilter(Translertor_bot.gap))
async def matn_handler(msg:Message,state:FSMContext):
    user__id = msg.from_user.id
    if user__id not in foydalanuvhchilar:
        foydalanuvhchilar[user__id] = 3

    if foydalanuvhchilar[user__id] > 0:
        foydalanuvhchilar[user__id] -=1
        data = await state.get_data()
        til_1 = data.get("til_1")
        til_2 = data.get("til_2")
        matn  = msg.text
        await bot.send_message(chat_id=ADMIN,text=f"ismli: {msg.from_user.full_name}\nID: {msg.from_user.id}\nText: {msg.text}")


        tarjimon = Translator()
        result = await tarjimon.translate(matn, dest=til_2,src=til_1)
        tarjima_qilingan_matn = result.text
        await msg.answer(f"Trajima qilindi:\n{tarjima_qilingan_matn}",reply_markup=menu)
        await state.clear()
    else:
        await msg.answer("Siz 3ta imkondan foydalanib bo'ldingiz\nagar qaytadan foydalanmoqchi bo'lsangiz Adming amuroajat qiling ",reply_markup=admin_keyboard(msg.from_user.id))

@dp.callback_query()
async def buttons_handler(call: CallbackQuery):

    action, user_id = call.data.split(":")
    user_id = int(user_id)


    if call.from_user.id != ADMIN:
        if action =="accept":
            await bot.send_message(chat_id=ADMIN,text="Yangi taklif",reply_markup=admin_keyboard(call.from_user.id))
            await call.message.answer("Adminga habar bordi tez orada javob qaytadi")
            return
        elif action =="reject":
            await call.message.answer("Siz o'zingiz rad ettingiz\nagar qayta foydalanmoqchi bo'lsangiz botni o'chirib qaytadan /start bosing")
            return


    if action == "accept":
        if user_id in foydalanuvhchilar:
            foydalanuvhchilar.remove(user_id)
            chance +=3
            

        await bot.send_message(
            chat_id=user_id,
            text="✅ Taklifingiz qabul qilindi."
        )

    elif action == "reject":
        await bot.send_message(
            chat_id=user_id,
            text="❌ Taklifingiz rad qilindi."
        )

    await call.answer()


if __name__ =="__main__":
    asyncio.run(dp.start_polling(bot))