from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from src.database.crud import (add_chat as add_chat_db, search_chat, send_message as send_message_db,
                               search_chat_with_user, search_chat_with_id, get_user_chats, get_all_texts_in_chat)
from src.exceptions.chat_exceptions import ChatExistException, ChatNotFoundException


class ChatService:

    @staticmethod
    async def add_chat(name: str, users: List[int], db: AsyncSession):
        exist_chat = await search_chat(name=name, db=db)
        if exist_chat:
            raise ChatExistException
        chat = await add_chat_db(name=name, users=users, db=db)
        return chat

    @staticmethod
    async def send_message(chat: int, author: int, text: str, db: AsyncSession):
        if not await search_chat_with_id(chat_id=chat, db=db):
            raise ChatNotFoundException
        if await search_chat_with_user(chat=chat, author=author, db=db):
            message = await send_message_db(chat=chat, author=author, text=text, db=db)
            return message
        raise ChatNotFoundException

    @staticmethod
    async def get_all_user_chats(user_id: int, db: AsyncSession):
        chats = await get_user_chats(user_id=user_id, db=db)
        chats = sorted(chats, key=lambda x: x.id, reverse=True)
        if chats:
            return [
                {
                    "id": chat.id,
                    "name": chat.name,
                    "users": chat.users,
                    "created_at": chat.created_at.isoformat() if chat.created_at else None
                }
                for chat in chats
            ]
        raise ChatNotFoundException

    @staticmethod
    async def get_all_messages_in_chat(chat_id, db: AsyncSession):
        messages = await get_all_texts_in_chat(chat_id=chat_id, db=db)
        if messages:
            return [
                {
                    "id": message.id,
                    "chat": message.chat,
                    "author": message.author,
                    "text": message.text,
                    "created_at": message.created_at.isoformat() if message.created_at else None
                }
                for message in messages
            ]
        raise ChatNotFoundException
