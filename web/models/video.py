from sqlalchemy import Column, Integer, String
from database.database import Base


class Video(Base):
    __tablename__ = "video"

    id = Column(Integer, primary_key=True)
    url = Column(String)
    tag = Column(String, nullable=True)
    youtube_id = Column(String, nullable=True)

    def __str__(self):
        return f"{self.id}:{self.url}"
