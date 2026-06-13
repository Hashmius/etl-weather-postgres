# 🌦️ ETL Weather Pipeline: OpenWeather API → PostgreSQL (Star Schema)

## 📌 Project Overview

This project is a complete **ETL (Extract, Transform, Load) pipeline** that fetches real-time weather data from the **OpenWeather API**, processes it using Python, and loads it into a **PostgreSQL data warehouse** structured using a **star schema design**.

It demonstrates real-world **data engineering concepts**, including API integration, data transformation, relational modeling, and SQL analytics.

---

## 🏗️ Architecture

OpenWeather API
↓
Extract (Python - requests)
↓
Transform (data cleaning & structuring)
↓
Load (PostgreSQL)
↓
Star Schema Data Warehouse
↓
SQL Analytics Queries

## 🗄️ Database Schema (Star Schema)

### Dimension Tables

- `dim_city` → City details (name, country)
- `dim_weather` → Weather conditions (main, description)
- `dim_date` → Date breakdown (day, month, year)

### Fact Table

- `fact_weather` → Weather metrics:
  - temperature
  - humidity
  - pressure
  - wind speed

---

## ⚙️ Tech Stack

- Python 🐍
- PostgreSQL 🐘
- OpenWeather API 🌦️
- psycopg2
- requests
- python-dotenv

---

## 📁 Project Structure

etl-weather-postgres/
│
├── src/
│ ├── extract.py # Fetch data from API
│ ├── transform.py # Clean & structure data
│ ├── load.py # Load into PostgreSQL
│ └── pipeline.py # ETL orchestrator
│
├── sql/
│ └── schema.sql # Star schema definition
│
├── tests/
│
├── .env # API + DB credentials (NOT pushed to GitHub)
├── requirements.txt
└── README.md

---

## 🚀 How to Run the Project

### 1. Clone Repository

```bash
git clone https://github.com/your-username/etl-weather-postgres.git
cd etl-weather-postgres

```

## Install Dependencies

pip3 install -r requirements.txt
