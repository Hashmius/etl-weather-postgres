from extract import get_weather
from transform import transform_weather
from load import load_data

def run_pipeline():
    cities = ["Lahore", "Karachi", "Islamabad"]

    for city in cities:
        print(f"Processing: {city}")

        raw = get_weather(city)
        clean = transform_weather(raw)
        load_data(clean)

        print(f"Done: {city}\n")

if __name__ == "__main__":
    run_pipeline()