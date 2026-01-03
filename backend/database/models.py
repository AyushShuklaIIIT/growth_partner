from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from .db import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    completed = Column(Boolean, default=False)
    xp = Column(Integer, default=10)
    created_at = Column(DateTime, default=datetime.utcnow)


class GameState(Base):
    __tablename__ = "game_state"

    id = Column(Integer, primary_key=True)
    xp = Column(Integer, default=0)
    level = Column(Integer, default=1)
    hp = Column(Integer, default=100)
