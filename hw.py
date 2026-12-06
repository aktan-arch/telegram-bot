from datetime import datetime
import random

from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database.queries import add_user

router = Router()

class TrialLessonForm(StatesGroup):
    name = State()
    age = State()
    phone = State()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Для заполнения анкеты напишите /form")

@router.message(Command("form"))
async def cmd_form(message: types.Message, state: FSMContext):
    await state.set_state(TrialLessonForm.name)
    await message.answer("Как вас зовут?")

@router.message(TrialLessonForm.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(TrialLessonForm.age)
    await message.answer("Сколько вам лет?")

@router.message(TrialLessonForm.age)
async def get_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите возраст числом:")
        return
    await state.update_data(age=int(message.text))
    await state.set_state(TrialLessonForm.phone)
    await message.answer("Введите номер телефона:")

@router.message(TrialLessonForm.phone)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)
    data = await state.get_data()

    add_user(data['name'], data['age'], data['phone'])

    await message.answer(
        f"✅ Запись сохранена в базу!\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Телефон: {data['phone']}"
    )
    await state.clear()

@router.message(Command("time"))
async def cmd_time(message: types.Message):
    now = datetime.now()
    await message.answer(f"Сейчас: {now.strftime('%d.%m.%Y %H:%M')}")

@router.message(Command("random"))
async def cmd_random(message: types.Message):
    await message.answer(f"Твоё число: {random.randint(1, 100)}")