import datetime
import uuid

import bcrypt
from pydantic import EmailStr
from sqlalchemy.orm import validates
from sqlmodel import AutoString, Field, SQLModel


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"


class User(SQLModel, table=True):
    __tablename__ = "user"
    # __table_args__ = (UniqueConstraint("email", name="User_email_idx"),)

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True, nullable=False)
    email: EmailStr = Field(nullable=False, unique=True, sa_type=AutoString)
    name: str = Field(nullable=False)
    password: str = Field(nullable=False)

    @validates("email")  # sqlalchemy
    def validate_email(cls, key, address):
        assert "@" in address
        return address

    @validates("password")  # sqlalchemy
    def validate_password(cls, key, password):
        assert len(password) >= 6
        hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        return hashed_password.decode("utf-8")


class Conversation(SQLModel, table=True):
    __tablename__ = "conversation"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True, nullable=False)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    start_time: datetime.datetime = Field(nullable=False)
    end_time: datetime.datetime = Field(nullable=False)


class Message(SQLModel, table=True):
    __tablename__ = "message"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    conversation_id: uuid.UUID = Field(foreign_key="conversation.id", nullable=False)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    timestamp_msg: datetime.datetime = Field(nullable=False)
    role: str = Field(nullable=False)
    content: str = Field(nullable=False)
