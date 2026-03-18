from config.database import connect_db
from fastapi import FastAPI

from dotenv import load_dotenv

from routers.user import router as user_router 
from routers.match import router as match_router 
load_dotenv()

app = FastAPI()
connect_db()


app.include_router(user_router)
app.include_router(match_router)
@app.get("/")
def read_root():
    return {"Hello": "World"}


