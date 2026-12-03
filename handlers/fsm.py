from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

router = Router()


class MovieForm(StatesGroup):
    title = State()
    genre = State()
    rating = State()


@router.message(Command("form"))
async def start_form(message: Message, state: FSMContext):
    await state.set_state(MovieForm.title)
    await message.answer("Как называется фильм?")


@router.message(MovieForm.title)
async def get_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(MovieForm.genre)
    await message.answer("Какой жанр?")


@router.message(MovieForm.genre)
async def get_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await state.set_state(MovieForm.rating)
    await message.answer("Оценка от 1 до 10?")


@router.message(MovieForm.rating)
async def get_rating(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Оценка должна быть числом, попробуй ещё раз")
        return
    await state.update_data(rating=message.text)
    data = await state.get_data()
    await message.answer(
        f"Название: {data['title']}\n"
        f"Жанр: {data['genre']}\n"
        f"Оценка: {data['rating']}"
    )
    await state.clear()