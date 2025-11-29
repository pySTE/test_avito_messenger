from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from src.database.crud import (add_chat as add_chat_db, search_chat, send_message as send_message_db,
                               search_chat_with_user, search_chat_with_id, get_user_chats, get_all_texts_in_chat,
                               get_last_message_in_chat, exist_message_in_chat)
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
        ch1 = []
        for i in chats:
            last_message = await get_last_message_in_chat(i.id, db=db)
            msg_exist = await exist_message_in_chat(i.id, db=db)
            if msg_exist:
                if last_message:
                    ch1.append({
                        "id": i.id,
                        "name": i.name,
                        "users": i.users,
                        "created_at": i.created_at.isoformat() if i.created_at else None,
                        "last_message": last_message
                    })
        ch1 = sorted(ch1, key=lambda x: x['last_message'], reverse=True)
        if ch1:
            return [
                {
                    "id": i['id'],
                    "name": i['name'],
                    "users": i['users'],
                    "created_at": i['created_at']
                }
                for i in ch1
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
