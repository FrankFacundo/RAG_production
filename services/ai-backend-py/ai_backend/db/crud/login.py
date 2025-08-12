from ai_backend.core.security import verify_password
from ai_backend.models.models import User
from sqlmodel import Session, select


async def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    result_db = await session.exec(statement)
    session_user = result_db.first()

    return session_user


async def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = await get_user_by_email(session=session, email=email)
    if not db_user:
        return None
    if not verify_password(password, db_user.password):
        return None
    return db_user
