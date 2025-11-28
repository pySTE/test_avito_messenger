from sqlalchemy.ext.asyncio import AsyncSession

from src.database.crud import add_user as add_user_db, search_user
from src.exceptions.user_exceptions import UserFoundError


class UserService:

    @staticmethod
    async def add_user(username: str, db: AsyncSession):
        user_found = await search_user(username=username, db=db)
        if user_found:
            raise UserFoundError
        user = await add_user_db(username=username, db=db)
        print(user)
        return user
