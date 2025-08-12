from ai_backend.actions.user import UserActions
from ai_backend.db.db import get_db_session
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

user_router = APIRouter()


@user_router.post("/signup/")
def signup(
    user: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db_session()),
):
    db_user = UserActions.get_user(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    UserActions.create_user(db=db, username=user.username, password=user.password)
    return {"message": "User created successfully"}
