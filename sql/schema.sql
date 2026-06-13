CREATE TABLE dim_city (
    city_id SERIAL PRIMARY KEY,
    city_name VARCHAR(100),
    country VARCHAR(100)
);

CREATE TABLE dim_weather (
    weather_id SERIAL PRIMARY KEY,
    main_weather VARCHAR(50),
    description VARCHAR(100)
);

CREATE TABLE dim_date (
    date_id SERIAL PRIMARY KEY,
    date DATE,
    day INT,
    month INT,
    year INT
);

CREATE TABLE fact_weather (
    fact_id SERIAL PRIMARY KEY,
    city_id INT REFERENCES dim_city(city_id),
    weather_id INT REFERENCES dim_weather(weather_id),
    date_id INT REFERENCES dim_date(date_id),
    temperature FLOAT,
    humidity INT,
    pressure INT,
    wind_speed FLOAT
);