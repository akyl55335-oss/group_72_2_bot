import aiosqlite
from database import queries

path_db = "database/bot.db"


async def create_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_movies)
        await conn.execute(queries.table_movies_detail)
        await conn.execute(queries.table_products)
        await conn.execute(queries.table_products_detail)
        await conn.commit()
    print('База данных подключена!')


# ---------- Фильмы ----------

async def add_movie(title, genre, rating):
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.insert_movie, (title, genre, rating))
        await conn.commit()
        return cursor.lastrowid


async def add_movie_detail(movie_id, year, director):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_movie_detail, (movie_id, year, director))
        await conn.commit()


async def get_movies_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_movies)
        return await cursor.fetchall()


# ---------- Товары ----------

async def add_product_db(product_id, name, price, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product, (name, price, photo, product_id))
        await conn.commit()


async def add_details_db(product_id, category, description):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product_detail, (category, description, product_id))
        await conn.commit()


async def get_products_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_products)
        return await cursor.fetchall()