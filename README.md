# Video service bot

FastAPI video metadata service and Telegram bot with separate dependency sets.

The web application is a Uvicorn factory in web/main.py. The list and lookup routes depend on an async SQLAlchemy session. The original create path can delete unrelated rows. Use the independent local catalog demo for development until the intended retention policy is confirmed.
