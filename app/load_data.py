from app.database import SessionLocal
from data_processing import data_ptocess
from models import Weather
import pandas as pd

def nan_to_none(x):
    return x if pd.notna(x) else None

def load_data():
    db=SessionLocal()
    df=data_process("dataset/delhi_weather.csv")

    for _, row in df.iterrows():
        Weather=weather(
            date=nan_to_none(row["date"]),
            weather_condition=nan_to_none(row["weather_condition"]),
            temperature=nan_to_none(row["temperature"]),
            humidity=nan_to_none(row["humidity"]),
            pressure=nan_to_none(row["pressure"]),
            heat_index=nan_to_none(row["heat_index"])
        )
        db.add(weather)
    db.commit()
    db.close()

if __name__=="__main__":
    load_data()


