from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from src.models.user import User
from src.models.chat import Chat
from src.models.message import Message


async def add_user(username: str, db: AsyncSession):
    user = User(
        username=username
    )
    db.add(user)
    await db.commit()
    return user.id


async def search_user(username: str, db: AsyncSession):
    user = await db.execute(select(User).where(User.username == username))
    return user.scalars().first()


async def search_chat(name: str, db: AsyncSession):
    chat = await db.execute(select(Chat).where(Chat.name == name))
    return chat.scalars().first()


async def add_chat(name: str, users: List[int], db: AsyncSession):
    chat = Chat(
        name=name,
        users=users
    )
    db.add(chat)
    await db.commit()
    return chat.id


async def send_message(chat: int, author: int, text: str, db: AsyncSession):
    message = Message(
        chat=chat,
        author=author,
        text=text
    )
    db.add(message)
    await db.commit()
    return message.id


async def search_chat_with_user(author: int, chat: int, db: AsyncSession):
    chat_found_with_user = await db.execute(select(Chat).where(Chat.id == chat))
    if author in chat_found_with_user.scalars().first().users:
        return True
    return False


async def search_chat_with_id(chat_id: int, db: AsyncSession):
    chat = await db.execute(select(Chat).where(Chat.id == chat_id))
    return chat.scalars().first()


async def get_user_chats(user_id: int, db: AsyncSession):
    result = await db.execute(
        select(Chat).where(Chat.users.any(user_id))
    )
    return result.scalars().all()


async def get_all_texts_in_chat(chat_id: int, db: AsyncSession):
    result = await db.execute(
        select(Message).where(Message.chat == chat_id)
    )
    return result.scalars().all()


async def get_last_message_in_chat(chat: int, db: AsyncSession):
    result = await db.execute(
        select(func.max(Message.id)).where(Message.chat == chat)
    )
    return result.scalar()


async def exist_message_in_chat(chat: int, db: AsyncSession):
    result = await db.execute(
        select(Message).where(Message.chat == chat)
    )
    return result.scalars().first()
