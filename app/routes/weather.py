from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud import (
    get_weather_by_date,
    get_weather_by_month,
    get_temperature_stats
)

router = APIRouter(prefix="/weather", tags=["Weather API"])


# 🔹 Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/by-date")
def fetch_weather_by_date(
    date: str = Query(..., description="Format: YYYY-MM-DD"),
    db: Session = Depends(get_db)
):
    """
    Retrieve weather details for a specific date.
    """
    return get_weather_by_date(db, date)

@router.get("/by-month")
def fetch_weather_by_month(
    month: int = Query(..., ge=1, le=12, description="Month (1-12)"),
    db: Session = Depends(get_db)
):
    """
    Retrieve weather details for a given month across all years.
    """
    return get_weather_by_month(db, month)


@router.get("/temperature-stats")
def fetch_temperature_stats(
    year: int = Query(..., description="Enter year (e.g., 2015)"),
    db: Session = Depends(get_db)
):
    """
    Get min, median, and max temperature for each month of a given year.
    """
    return get_temperature_stats(db, year)