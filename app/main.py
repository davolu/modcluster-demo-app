from fastapi import FastAPI, HTTPException

from app import db

app = FastAPI(title="modcluster-demo-app")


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


@app.post("/items")
def create_item(name: str) -> dict:
    db.add_item(name)
    return {"name": name}
