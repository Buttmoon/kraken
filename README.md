# Video metadata service

A FastAPI prototype for storing and finding video links. A separate Telegram bot under `bot/` handles the welcome flow. The API does not download media.

## Run locally

Use Python 3.12 and a disposable PostgreSQL database. Create a virtual environment, install dependencies and copy .env.example to .env in the repository root. Set the database name, user and password for the local instance. From the root run

    python -m pip install -r requirements/test.txt
    cd web
    python -m pytest -q
    python -m alembic upgrade head
    python -m uvicorn main:get_app --factory --host 127.0.0.1

The test runs without PostgreSQL. It creates a temporary SQLite database and exercises both lookup paths, retention and error responses. Run migrations only on a database you intend to change. To provision a local database with Docker Compose, set DB_PASS in .env and run `docker compose up -d --wait db` at the repository root before applying migrations. Set DB_PORT to a free port if 5432 is occupied. Compose starts only PostgreSQL. The API and bot run separately.

## Try it

    curl -X POST http://127.0.0.1:8000/api/kraken-video/ -H "Content-Type: application/json" -d '{"url":"https://example.org/clip","youtube_id":"clip"}'
    curl 'http://127.0.0.1:8000/api/kraken-video/?youtube_id=clip'
    curl http://127.0.0.1:8000/api/list-kraken-videos/

Each request uses an async SQLAlchemy transaction. Inserts preserve existing rows. Lookup prefers youtube_id over url, returns 404 for a miss and 422 for an empty query. Duplicate links are allowed and the list is unpaginated. Keep this unauthenticated prototype on loopback. The standalone bot has its own dependencies in requirements/bot.txt and is outside the API test.
