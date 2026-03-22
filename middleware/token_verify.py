from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from utils.helpers import verify_token

security = HTTPBearer()

def verify_user(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials

    result = verify_token(token)

    if not result:
        raise HTTPException(status_code=401, detail="Invalid")

    return result