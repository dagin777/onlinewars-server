from fastapi import FastAPI
import random

app = FastAPI()

players = {}

@app.get("/")
def home():
    return {"status": "online"}