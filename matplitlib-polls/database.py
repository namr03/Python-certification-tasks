import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

SELECT_POLLS_AND_VOTES = """
SELECT polls.title, COUNT(votes.option_id) from polls
JOIN options on options.poll_id = polls.id
JOIN votes on options.id = votes.option_id
GROUP BY polls.title"""

conn_params = {
    "host": os.getenv("DB_HOST"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT")
    }
connection = psycopg2.connect(**conn_params)
connection.autocommit = True


def get_polls_and_votes():
    with connection:
        with connection.cursor() as cursor:
            cursor.execute(SELECT_POLLS_AND_VOTES)
            return cursor.fetchall()