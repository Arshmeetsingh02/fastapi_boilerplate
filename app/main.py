from fastapi import FastAPI
from app.api.v1 import auth, users
from app.db.session import engine, Base
import logging

logging.basicConfig(level=logging.INFO)

# create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Auth Boilerplate")

app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])

@app.get("/")
def root():
    return {"msg": "FastAPI Auth Boilerplate is running"}
