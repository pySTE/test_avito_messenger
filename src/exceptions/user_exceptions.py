from fastapi import HTTPException


class UserFoundError(HTTPException):
    def __init__(self):
        super().__init__(status_code=409)
