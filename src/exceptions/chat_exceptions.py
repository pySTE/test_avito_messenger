from fastapi import HTTPException


class ChatExistException(HTTPException):
    def __init__(self):
        super().__init__(status_code=409)


class ChatNotFoundException(HTTPException):
    def __init__(self):
        super().__init__(status_code=404)
