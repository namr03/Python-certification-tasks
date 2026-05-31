import os
import datetime
import psycopg2
from dotenv import load_dotenv

load_dotenv()

CREATE_MOVIES_TABLE = """CREATE TABLE IF NOT EXISTS movies (
id SERIAL PRIMARY KEY,
title TEXT,
release_timestamp REAL);
"""
CREATE_USERS_TABLE = """CREATE TABLE IF NOT EXISTS users (
username TEXT primary key);"""


CREATE_WATCHLIST_TABLE = """CREATE TABLE IF NOT EXISTS watchlist (
user_username TEXT,
movie_id INTEGER,
FOREIGN KEY(user_username) REFERENCES users (username),
FOREIGN KEY(movie_id) REFERENCES movies (id)
);"""


INSERT_MOVIES_TABLE = "INSERT INTO movies (title,release_timestamp)VALUES (%s,%s);"
INSERT_USERS = "INSERT INTO users (username) VALUES (%s);"
DELETE_MOVIE = "DELETE FROM movies WHERE title = %s;"
SELECT_ALL_MOVIES = "SELECT * FROM movies"
SELECT_UPCOMING_MOVIES = "SELECT * FROM movies where release_timestamp > %s;"
SELECT_WATCHED_MOVIES = """SELECT movies.* FROM movies
JOIN watchlist ON movies.id = watchlist.movie_id
JOIN users ON users.username = watchlist.user_username
WHERE users.username = %s;"""
INSERT_WATCHED_MOVIE =  "INSERT INTO watchlist (user_username, movie_id) VALUES (%s,%s);"
SEARCH_MOVIES = "SELECT * FROM movies WHERE title LIKE %s;"
CREATE_RELEASE_INDEX = "CREATE INDEX IF NOT EXISTS idx_movies_release on movies(release_timestamp);"

conn_params = {
    "host": os.getenv("DB_HOST"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT")
}

connection = psycopg2.connect(**conn_params)
connection.autocommit = True

def create_tables():
    with connection.cursor() as cursor:
        cursor.execute(CREATE_MOVIES_TABLE)
        cursor.execute(CREATE_USERS_TABLE)
        cursor.execute(CREATE_WATCHLIST_TABLE)
        cursor.execute(CREATE_RELEASE_INDEX)

def add_user(username):
    with connection.cursor() as cursor:
        cursor.execute(INSERT_USERS, (username,))

def add_movie(title, release_timestamp,):
    with connection.cursor() as cursor:
        cursor.execute(INSERT_MOVIES_TABLE, (title, release_timestamp,))

def get_movies(upcoming = False):
    with connection.cursor() as cursor:
        if upcoming:
            today_timestamp = datetime.datetime.today().timestamp()
            cursor.execute(SELECT_UPCOMING_MOVIES, (today_timestamp,))
        else:
            cursor.execute(SELECT_ALL_MOVIES)
        return cursor.fetchall()

def search_movies(search_term):
    with connection.cursor() as cursor:
        cursor.execute(SEARCH_MOVIES ,(f"%{search_term}%",))
        return cursor.fetchall()

def watch_movie(username,movie_id):
    with connection.cursor() as cursor:
        cursor.execute(INSERT_WATCHED_MOVIE, (username, movie_id,))

def get_watched_movies(username):
    with connection.cursor() as cursor:
        cursor.execute(SELECT_WATCHED_MOVIES, (username,))
        return cursor.fetchall()
