from datetime import datetime
import random

from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

router = Router()


class TrialLessonForm(StatesGroup):
    name = State()
    age = State()
    phone = State()


@router.message(Command("form"))
async def cmd_form(message: types.Message, state: FSMContext):
    await state.set_state(TrialLessonForm.name)
    await message.answer("Запись на пробный урок началась!\n\nНапишите ваше имя:")


@router.message(TrialLessonForm.name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(TrialLessonForm.age)
    await message.answer("Сколько вам лет? (Напишите числом):")


@router.message(TrialLessonForm.age)
async def process_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("⚠️ Пожалуйста, введите возраст корректным числом (например: 18):")
        return

    age = int(message.text)
    if age < 5 or age > 100:
        await message.answer("⚠️ Пожалуйста, введите реальный возраст (от 5 до 100):")
        return

    await state.update_data(age=age)
    await state.set_state(TrialLessonForm.phone)
    await message.answer("Напишите ваш номер телефона (например: +996 700 123 456):")


@router.message(TrialLessonForm.phone)
async def process_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)

    data = await state.get_data()

    result_text = (
        "✅ **Анкета успешно заполнена!**\n\n"
        f"👤 **Имя:** {data['name']}\n"
        f"🎂 **Возраст:** {data['age']}\n"
        f"📞 **Телефон:** {data['phone']}"
    )

    await message.answer(result_text, parse_mode="Markdown")

    await state.clear()


@router.message(Command("time"))
async def time_cmd(message: Message):
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {now}")

@router.message(Command("random"))
async def random_cmd(message: Message):
    await message.answer(f"Твоё случайное число: {random.randint(1, 100)}")
