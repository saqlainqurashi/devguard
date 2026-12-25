from fastapi import FastAPI
from auth import authenticate_user

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Sample application"}


@app.post("/login")
async def login(username: str, password: str):
    return authenticate_user(username, password)