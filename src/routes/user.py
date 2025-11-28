from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.user import UserService
from src.database.connection import get_db


router = APIRouter(prefix='/users', tags=['User'])


@router.post('/add')
async def add_user(username: str, db: AsyncSession = Depends(get_db)):
    result = await UserService.add_user(username, db)
    return {
        "id": result,
        "status": 201
            }
