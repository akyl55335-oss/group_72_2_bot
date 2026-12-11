# ---------- Фильмы (ДЗ) ----------

table_movies = """
    CREATE TABLE IF NOT EXISTS movies (
        movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        genre TEXT,
        rating INTEGER
    )
"""

table_movies_detail = """
    CREATE TABLE IF NOT EXISTS movies_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_id INTEGER NOT NULL,
        year TEXT,
        director TEXT
    )
"""

insert_movie = "INSERT INTO movies (title, genre, rating) VALUES (?, ?, ?)"

insert_movie_detail = "INSERT INTO movies_detail (movie_id, year, director) VALUES (?, ?, ?)"

get_movies = """
    SELECT m.title, m.genre, m.rating, md.year, md.director
    FROM movies m
    INNER JOIN movies_detail md ON m.movie_id = md.movie_id
"""


# ---------- Товары (урок) ----------

table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        photo TEXT,
        product_id INTEGER NOT NULL
    )
"""

table_products_detail = """
    CREATE TABLE IF NOT EXISTS products_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        product_id INTEGER NOT NULL
    )
"""

insert_product = "INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?)"

insert_product_detail = "INSERT INTO products_detail (category, description, product_id) VALUES (?, ?, ?)"

get_products = """
    SELECT pr.product_id, pr.name, pr.price, pr.photo, prd.category, prd.description
    FROM products pr
    INNER JOIN products_detail prd ON pr.product_id = prd.product_id
"""