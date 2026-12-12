# modcluster-demo-app

A small FastAPI service for managing users and items, used as a demo repository for ModCluster Code Review.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health` – liveness check
- `GET /users/{user_id}` – fetch a user by id
- `POST /items` – add an item
