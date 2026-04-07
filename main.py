from app.database import Base,SessionLocal,engine
from fastapi import FastAPI
from app.routes import weather


Base.metadata.create_all(bind=engine)

app=FastAPI(title="Weather API",version="1.0")

app.include_router(weather.router)

@app.get("/")
def root():
    return {"message":"API started running"}