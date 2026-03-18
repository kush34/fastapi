from fastapi import Request, HTTPException
from utils.helpers import verify_token


def verify_user(request: Request):
    token = request.headers.get("Authorization")

    if not token:
        raise HTTPException(status_code=401, detail="Unauthorized")

    result = verify_token(token)

    if not result:
        raise HTTPException(status_code=401, detail="Invalid")
