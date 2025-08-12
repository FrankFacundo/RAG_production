from ai_backend.models.user import User
from sqlalchemy.orm import Session


class UserActions:
    def get_user(db: Session, username: str):
        return db.query(User).filter(User.username == username).first()

    def create_user(db: Session, username: str, password: str):
        db_user = User(username=username, password=password)
        db.add(db_user)
        db.commit()
        # db.refresh(db_user)
        return db_user


#     def check_password(self, password):
#         with Session() as session:
#             user = session.execute(
#                 select(User).where(
#                     User.password
#                     == bcrypt.hashpw(
#                         password.encode("utf-8"), self.password.encode("utf-8")
#                     )
#                 )
#             ).first()
#             return user is not None

#     @classmethod
#     def find_by_email(cls, email):
#         with Session() as session:
#             result = session.execute(select(cls).where(cls.email == email))
#             return result.scalars().first()

#     @classmethod
#     def find_by_login(cls, login):
#         with Session() as session:
#             result = session.execute(select(cls).where(cls.name == login))
#             user = result.scalars().first()
#             if not user:
#                 result = session.execute(select(cls).where(cls.email == login))
#                 user = result.scalars().first()
#             return user
