from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from database.queries import add_user, add_course, get_joined_data, delete_user, update_user

router = Router()

class TrialLessonForm(StatesGroup):
    name = State()
    age = State()
    phone = State()
    course = State()
    level = State()

class DeleteForm(StatesGroup):
    confirm = State()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Напиши /trial чтобы записаться, /show чтобы посмотреть записи")

@router.message(Command("trial"))
async def cmd_trial(message: types.Message, state: FSMContext):
    await message.answer("Как тебя зовут?")
    await state.set_state(TrialLessonForm.name)

@router.message(TrialLessonForm.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Сколько тебе лет?")
    await state.set_state(TrialLessonForm.age)

@router.message(TrialLessonForm.age)
async def get_age(message: types.Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Напиши свой номер телефона")
    await state.set_state(TrialLessonForm.phone)

@router.message(TrialLessonForm.phone)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer("На какой курс хочешь? Python / Frontend / UX-UI")
    await state.set_state(TrialLessonForm.course)

@router.message(TrialLessonForm.course)
async def get_course(message: types.Message, state: FSMContext):
    await state.update_data(course=message.text)
    await message.answer("Твой уровень? Начинающий / Средний / Продвинутый")
    await state.set_state(TrialLessonForm.level)

@router.message(TrialLessonForm.level)
async def get_level(message: types.Message, state: FSMContext):
    await state.update_data(level=message.text)
    data = await state.get_data()
    add_user(data["name"], data["age"], data["phone"])
    add_course(data["phone"], data["course"], data["level"])
    await message.answer(
        f"✅ Запись сохранена!\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Телефон: {data['phone']}\n"
        f"Курс: {data['course']}\n"
        f"Уровень: {data['level']}"
    )
    await state.clear()

@router.message(Command("show"))
async def cmd_show(message: types.Message):
    rows = get_joined_data()
    if not rows:
        await message.answer("Пока нет записей")
        return
    for name, age, phone, course, level in rows:
        kb = InlineKeyboardBuilder()
        kb.button(text="🗑 Удалить", callback_data=f"delete:{phone}")
        await message.answer(
            f"{name}, {age} лет, {phone} - {course} ({level})",
            reply_markup=kb.as_markup()
        )

@router.callback_query(F.data.startswith("delete:"))
async def ask_delete(call: types.CallbackQuery, state: FSMContext):
    phone = call.data.split(":")[1]
    await state.update_data(phone=phone)
    await state.set_state(DeleteForm.confirm)
    kb = InlineKeyboardBuilder()
    kb.button(text="Да, удалить", callback_data="confirm_delete")
    kb.button(text="Отмена", callback_data="cancel_delete")
    kb.adjust(2)
    await call.message.answer(
        f"Точно удалить запись {phone}?",
        reply_markup=kb.as_markup()
    )
    await call.answer()

@router.callback_query(DeleteForm.confirm, F.data == "confirm_delete")
async def confirm_delete(call: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    delete_user(data["phone"])
    await call.message.answer("✅ Запись удалена")
    await state.clear()
    await call.answer()

@router.callback_query(DeleteForm.confirm, F.data == "cancel_delete")
async def cancel_delete(call: types.CallbackQuery, state: FSMContext):
    await call.message.answer("Отменено")
    await state.clear()
    await call.answer()

EMPLOYEES = [7794263514]

def is_employee(message):
    return message.from_user.id in EMPLOYEES

class AddForm(StatesGroup):
    name = State()
    age = State()
    phone = State()
    course = State()
    level = State()

class EditForm(StatesGroup):
    phone = State()
    new_name = State()

@router.message(Command("add"))
async def cmd_add(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        return
    await message.answer("Имя ученика?")
    await state.set_state(AddForm.name)

@router.message(AddForm.name)
async def add_name(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    await state.update_data(name=message.text)
    await message.answer("Возраст?")
    await state.set_state(AddForm.age)

@router.message(AddForm.age)
async def add_age(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    await state.update_data(age=int(message.text))
    await message.answer("Телефон?")
    await state.set_state(AddForm.phone)

@router.message(AddForm.phone)
async def add_phone(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    await state.update_data(phone=message.text)
    await message.answer("Курс?")
    await state.set_state(AddForm.course)

@router.message(AddForm.course)
async def add_course_name(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    await state.update_data(course=message.text)
    await message.answer("Уровень?")
    await state.set_state(AddForm.level)

@router.message(AddForm.level)
async def add_level(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    data = await state.get_data()
    add_user(data["name"], data["age"], data["phone"])
    add_course(data["phone"], data["course"], message.text)
    await message.answer("Добавлено!")
    await state.clear()

@router.message(Command("edit"))
async def cmd_edit(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        return
    await message.answer("Телефон ученика?")
    await state.set_state(EditForm.phone)

@router.message(EditForm.phone)
async def edit_phone(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    await state.update_data(phone=message.text)
    await message.answer("Новое имя?")
    await state.set_state(EditForm.new_name)

@router.message(EditForm.new_name)
async def edit_name(message: types.Message, state: FSMContext):
    if not is_employee(message):
        await message.answer("Вы не сотрудник!")
        await state.clear()
        return
    data = await state.get_data()
    update_user(data["phone"], message.text)
    await message.answer("Изменено!")
    await state.clear()    