from sqlalchemy.orm import Session

from database.session import engine


class DB:
    def __init__(self):
        self.sess = Session(
            bind=engine,
            autocommit=True,
            autoflush=False,
            expire_on_commit=True,
        )
