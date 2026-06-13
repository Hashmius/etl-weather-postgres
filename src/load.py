import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)

cur = conn.cursor()

def load_data(data):

    if not data:
        return

    # CITY
    cur.execute("""
        INSERT INTO dim_city (city_name, country)
        VALUES (%s, %s)
        RETURNING city_id
    """, (data["city"], data["country"]))
    city_id = cur.fetchone()[0]

    # WEATHER
    cur.execute("""
        INSERT INTO dim_weather (main_weather, description)
        VALUES (%s, %s)
        RETURNING weather_id
    """, (data["main_weather"], data["description"]))
    weather_id = cur.fetchone()[0]

    # DATE
    cur.execute("""
        INSERT INTO dim_date (date, day, month, year)
        VALUES (%s, %s, %s, %s)
        RETURNING date_id
    """, (
        data["date"],
        data["date"].day,
        data["date"].month,
        data["date"].year
    ))
    date_id = cur.fetchone()[0]

    # FACT TABLE
    cur.execute("""
        INSERT INTO fact_weather (
            city_id, weather_id, date_id,
            temperature, humidity, pressure, wind_speed
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        city_id,
        weather_id,
        date_id,
        data["temperature"],
        data["humidity"],
        data["pressure"],
        data["wind_speed"]
    ))

    conn.commit()