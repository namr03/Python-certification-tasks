import psycopg2
from psycopg2._psycopg import cursor

conn_params = {
    "host": "localhost",
    "dbname": "postgres",     # Twoja baza danych
    "user": "postgres",       # Twój użytkownik
    "password": "admin", # Wpisz tutaj swoje hasło
    "port": "5432"
}

conn = psycopg2.connect(**conn_params)

cursor = conn.cursor()
cursor.execute("SELECT * from car;")
first_car = cursor.fetchone()
print(first_car)
conn.close()