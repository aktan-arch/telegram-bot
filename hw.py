from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from database.queries import add_user, add_course, get_joined_data

router = Router()

class TrialLessonForm(StatesGroup):
    name = State()
    age = State()
    phone = State()
    course = State()
    level = State()

@router.message(Command("trial"))
async def start_trial(message: types.Message, state: FSMContext):
    await state.set_state(TrialLessonForm.name)
    await message.answer("Запись на пробный урок началась!\n\nКак вас зовут?")

@router.message(TrialLessonForm.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(TrialLessonForm.age)
    await message.answer("Сколько вам лет? (Введите число)")

@router.message(TrialLessonForm.age)
async def get_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Пожалуйста, введите возраст числом (например: 20):")
        return
    await state.update_data(age=message.text)
    await state.set_state(TrialLessonForm.phone)
    await message.answer("Введите ваш номер телефона:")

@router.message(TrialLessonForm.phone)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await state.set_state(TrialLessonForm.course)
    await message.answer("Какой курс хотите? (например: Python)")

@router.message(TrialLessonForm.course)
async def get_course(message: types.Message, state: FSMContext):
    await state.update_data(course=message.text)
    await state.set_state(TrialLessonForm.level)
    await message.answer("Какой у вас уровень? (Начинающий / Средний)")

@router.message(TrialLessonForm.level)
async def get_level(message: types.Message, state: FSMContext):
    await state.update_data(level=message.text)
    data = await state.get_data()

    add_user(data['name'], data['age'], data['phone'])
    add_course(data['phone'], data['course'], data['level'])

    await message.answer(f"✅ Записано!\nИмя: {data['name']}\nКурс: {data['course']}\nУровень: {data['level']}")
    await state.clear()

@router.message(Command("show"))
async def cmd_show(message: types.Message):
    rows = get_joined_data()
    if not rows:
        await message.answer("Пока нет записей")
        return
    text = "📋 Все записи (JOIN):\n\n"
    for name, age, phone, course, level in rows:
        text += f"{name}, {age} лет, {phone} - {course} ({level})\n"
    await message.answer(text)