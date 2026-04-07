from datetime import datetime
from sqlalchemy import extract,func
from statistics import median
from app.models import Weather
from sqlalchemy.orm import Session

def get_temperature_stats(db:Session,year:int):
    results=db.query(Weather).filter(extract('year',Weather.date)=='year').all()
    if not results:
        return {"message":f"not data found for year{year}"}
    stats={}
    for month in range(1,13):
        month_data=[w.temperature for w in results if w.date.month==month and w.temperature is not none]
        stats[month]={
            "min":float(min(month_data)) if month_data else None,
            "median":float(median(month_data)) if month_data else None,
            "max":float(max(month_data)) if month_data else None
        }
    return stats

def get_weather_by_date(db:Session,date_str:str):
    try:
        date_obj=datetime.strptime(date_str,"%y-%m-%d").date()
    except ValueError:
        return{"error":"Invalid date format"}

    results=db.query(Weather).filter(func.date(Weather.date)==date_obj).all()
    if not results:
        return{"message":"No data found"}
    
    return[
        {
            "id":w.id,
            "date":w.date,
            "weather_condition":w.weather_condition,
            "temperature":w.temperature,
            "pressure":w.pressure,
            "humidity":w.humidity,
            "heat_index":w.heat_index
        }
        for w in results
    ]

def get_weather_by_month(db:Session, month:int):
    if month<1 or month > 12:
        return{"message":"month must be between 1 and 12"}
    
    results=db.query(Weather).filter(extract('month',Weather.month)==month).all()
    
    if not results:
        return {"message": f"No data for month {month}."}
    
    return[
        {
            "id":w.id,
            "date":w.date,
            "weather_condition":w.weather_condition,
            "temperature":w.temperature,
            "pressure":w.pressure,
            "humidity":w.humidity,
            "heat_index":w.heat_index
        }
        for w in results
    ]


