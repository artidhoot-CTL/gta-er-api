from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/waits")

def get_waits():

    data = {
        "brampton":"3 hr",
        "etobicoke":"2 hr",
        "tgh":"4 hr",
        "oakville":"3 hr"
    }

    return data
