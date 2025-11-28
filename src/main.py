from fastapi import FastAPI
from src.routes.user import router as user_router
from src.routes.chat import router as chat_router


app = FastAPI()

app.include_router(user_router)
app.include_router(chat_router)
