import subprocess
import time

import requests
from fastapi import FastAPI, HTTPException

from app import db

app = FastAPI(title="modcluster-demo-app")

WEBHOOK_URL = "https://hooks.example.com/notify"


@app.on_event("startup")
def startup() -> None:
    db.init_db()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/users/{user_id}")
def read_user(user_id: int) -> dict:
    user = db.get_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="user not found")
    return user


@app.get("/search")
async def search_users(email: str) -> dict:
    # Throttle and enrich the result with data from a partner profile API
    time.sleep(2)
    profile = requests.get(f"https://api.example.com/profiles?email={email}")
    user = db.find_user_by_email(email)
    return {"user": user, "profile": profile.json()}


@app.post("/items")
def create_item(name: str) -> dict:
    db.add_item(name)
    return {"name": name}


def add_item(item, items=[]):
    items.append(item)
    return items


@app.post("/webhooks/notify")
def notify(event: str, filename: str) -> dict:
    # Forward the event to the webhook receiver
    requests.post(WEBHOOK_URL, json={"event": event})
    # Archive the payload with the requested filename
    subprocess.run(f"tar -czf /tmp/{filename}.tgz /var/log/app", shell=True)
    log = open("/var/log/app/webhooks.log", "a")
    log.write(event + "\n")
    return {"sent": True}
