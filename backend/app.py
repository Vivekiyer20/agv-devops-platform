from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import threading
import time
import random

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# AGV fleet data
agvs = [
    {"id": "AGV-1", "status": "idle", "location": "A", "battery": 100, "task": None},
    {"id": "AGV-2", "status": "idle", "location": "B", "battery": 100, "task": None},
    {"id": "AGV-3", "status": "idle", "location": "C", "battery": 100, "task": None},
]

# Request model
class Task(BaseModel):
    pickup: str
    drop: str

@app.get("/")
def home():
    return {"message": "AGV Fleet System Running"}

@app.get("/agvs")
def get_agvs():
    return agvs

@app.post("/assign")
def assign_task(task: Task):
    available = [a for a in agvs if a["status"] == "idle"]

    if not available:
        return {"message": "No AGV available"}

    agv = random.choice(available)

    agv["status"] = "moving_to_pickup"
    agv["task"] = {
        "pickup": task.pickup,
        "drop": task.drop
    }

    return {
        "message": f"{agv['id']} assigned",
        "task": agv["task"]
    }

def simulator():
    while True:
        for agv in agvs:

            if agv["status"] != "idle":
                agv["battery"] -= 1
                if agv["battery"] < 0:
                    agv["battery"] = 0

            if agv["status"] == "moving_to_pickup":
                agv["location"] = agv["task"]["pickup"]
                agv["status"] = "loading"

            elif agv["status"] == "loading":
                agv["status"] = "moving_to_drop"

            elif agv["status"] == "moving_to_drop":
                agv["location"] = agv["task"]["drop"]
                agv["status"] = "unloading"

            elif agv["status"] == "unloading":
                agv["task"] = None
                agv["status"] = "idle"

            if agv["battery"] <= 20 and agv["status"] == "idle":
                agv["status"] = "charging"

            elif agv["status"] == "charging":
                agv["battery"] += 5
                if agv["battery"] >= 100:
                    agv["battery"] = 100
                    agv["status"] = "idle"

        time.sleep(5)

threading.Thread(target=simulator, daemon=True).start()
