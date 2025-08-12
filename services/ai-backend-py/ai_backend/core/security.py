from datetime import datetime, timedelta
from typing import Any

from ai_backend.core.config import settings
from jose import jwt
from passlib.context import CryptContext
from passlib.exc import UnknownHashError

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


ALGORITHM = "HS256"


def create_access_token(subject: str | Any, expires_delta: timedelta) -> str:
    expire = datetime.utcnow() + expires_delta
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_token(token):
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=ALGORITHM)
    token_data = payload
    return token_data


def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        result = pwd_context.verify(plain_password, hashed_password)
    except UnknownHashError:
        return False
    return result


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)
