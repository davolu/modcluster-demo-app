# modcluster-demo-app

A small FastAPI service for managing users and items, used as a demo repository for [ModCluster Code Review](https://modcluster.com/code-review).

**Try ModCluster Code Review:** https://modcluster.com/code-review (free for 50 pull requests a month)

**See it in action:** [Pull request #1](https://github.com/davolu/modcluster-demo-app/pull/1) has planted security and reliability bugs, reviewed live by ModCluster's 6 specialist models running on CPU.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health` – liveness check
- `GET /users/{user_id}` – fetch a user by id
- `POST /items` – add an item
