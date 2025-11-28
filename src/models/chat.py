from datetime import datetime

from sqlalchemy import Column, Integer, DateTime, String, ARRAY
from sqlalchemy.orm import declarative_base


Base = declarative_base()


class Chat(Base):
    __tablename__ = 'chats'
    id = Column(Integer, primary_key=True, unique=True)
    name = Column(String, unique=True)
    users = Column(ARRAY(Integer))
    created_at = Column(DateTime, default=datetime.now)
