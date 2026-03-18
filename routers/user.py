from fastapi import APIRouter, HTTPException
from utils.helpers import hash_password, verify_password, create_access_token
from db.mongo import user_collection
from models.user import User
from models.user import Credentials

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
def register_user(user: User):
    """This function creates an account for a user"""
    hashed = hash_password(user.password)

    user_dict = user.model_dump()
    user_dict["password"] = hashed
    result = user_collection.insert_one(user_dict)
    return str(result.inserted_id)


@router.post("/login")
def login_user(credentials: Credentials):
    """This function logs the user with correct credentials"""
    req_user = credentials.model_dump()

    db_user = user_collection.find_one({"email": req_user["email"]})

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not verify_password(credentials.password, db_user["password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token({"sub": str(db_user["_id"])})
    
    return {"access_token": token, "token_type": "bearer"}
