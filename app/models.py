from app.database import Base
from app.database import SessionLocal
from sqlalchemy import Column,Integer,Float,String,DateTime

class Weather(Base):
    __tablename__="weather_data"

    id=Column(Integer,primary_key=True)
    date=Column(DateTime)
    temperature=Column(Float)
    humidity=Column(Float)
    pressure=Column(Float)
    heat_index=Column(Float)
    weather_condition=Column(String(50))
    