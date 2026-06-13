from datetime import datetime

def transform_weather(data):
    if not data:
        return None

    transformed = {
        "city": data["name"],
        "country": data["sys"]["country"],
        "main_weather": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"],
        "date": datetime.now().date()
    }

    return transformed