from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.chat import ChatService
from src.database.connection import get_db


router = APIRouter(prefix='/chats', tags=['Chats'])


@router.post('/add')
async def add_chat(name: str, users: List[int], db: AsyncSession = Depends(get_db)):
    result = await ChatService.add_chat(name=name, users=users, db=db)
    return {
        "id": result,
        "status": 201
    }


@router.post('/send_message')
async def send_message(chat: int, author: int, text: str, db: AsyncSession = Depends(get_db)):
    result = await ChatService.send_message(chat=chat, author=author, text=text, db=db)
    return {
        "id": result,
        "status": 200
    }


@router.get('/get_all_chats')
async def get_all_chats(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await ChatService.get_all_user_chats(user_id, db=db)
    return {
        "chats": result,
        "status": 200
    }


@router.get('/get_all_messages')
async def get_all_messages(chat_id: int, db: AsyncSession = Depends(get_db)):
    result = await ChatService.get_all_messages_in_chat(chat_id=chat_id, db=db)
    return {
        "messages": result,
        "status": 200
    }
