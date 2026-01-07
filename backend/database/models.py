from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime, timezone
from .db import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    completed = Column(Boolean, default=False)
    xp = Column(Integer, default=10)
    priority = Column(String, default="Medium")
    deadline = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))


class GameState(Base):
    __tablename__ = "game_state"

    id = Column(Integer, primary_key=True)
    xp = Column(Integer, default=0)
    level = Column(Integer, default=1)
    hp = Column(Integer, default=100)
