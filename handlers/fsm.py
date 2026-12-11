from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from database.main_db import add_movie, add_movie_detail, get_movies_db

router = Router()


class MovieForm(StatesGroup):
    title = State()
    genre = State()
    rating = State()
    year = State()
    director = State()


@router.message(Command("movies"))
async def show_movies(message: Message):
    movies = await get_movies_db()

    if not movies:
        await message.answer("Фильмов пока нет")
        return

    for title, genre, rating, year, director in movies:
        await message.answer(
            f"Название: {title}\n"
            f"Жанр: {genre}\n"
            f"Оценка: {rating}\n"
            f"Год: {year}\n"
            f"Режиссёр: {director}"
        )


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
    if not message.text or not message.text.isdecimal() or not 1 <= int(message.text) <= 10:
        await message.answer("Оценка должна быть числом от 1 до 10, попробуй ещё раз")
        return
    await state.update_data(rating=message.text)
    await state.set_state(MovieForm.year)
    await message.answer("В каком году вышел фильм?")


@router.message(MovieForm.year)
async def get_year(message: Message, state: FSMContext):
    await state.update_data(year=message.text)
    await state.set_state(MovieForm.director)
    await message.answer("Кто режиссёр?")


@router.message(MovieForm.director)
async def get_director(message: Message, state: FSMContext):
    await state.update_data(director=message.text)
    data = await state.get_data()

    movie_id = await add_movie(data['title'], data['genre'], int(data['rating']))
    await add_movie_detail(movie_id, data['year'], data['director'])

    await message.answer(
        f"Название: {data['title']}\n"
        f"Жанр: {data['genre']}\n"
        f"Оценка: {data['rating']}\n"
        f"Год: {data['year']}\n"
        f"Режиссёр: {data['director']}"
    )
    await state.clear()