from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime


Base = declarative_base()


class Message(Base):
    __tablename__ = 'messages'

    id = Column(Integer, primary_key=True, unique=True)
    chat = Column(Integer)
    author = Column(Integer)
    text = Column(String)
    created_at = Column(DateTime, default=datetime.now)
