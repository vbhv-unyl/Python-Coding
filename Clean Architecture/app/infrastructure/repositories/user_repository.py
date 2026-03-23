from sqlalchemy.orm import Session

from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository
from app.infrastructure.database.models import UserModel


class SQLUserRepository(UserRepository):
    """SQLAlchemy implementation of the UserRepository interface."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        db_user = UserModel(name=user.name, email=user.email)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)

        return User(db_user.id, db_user.name, db_user.email)

    def get_by_id(self, user_id: int):
        db_user = self.db.query(UserModel).filter(UserModel.id == user_id).first()

        if not db_user:
            return None

        return User(db_user.id, db_user.name, db_user.email)

    def list(self):
        users = self.db.query(UserModel).all()
        return [User(u.id, u.name, u.email) for u in users]

    def update(self, user: User):
        db_user = self.db.query(UserModel).filter(UserModel.id == user.id).first()

        db_user.name = user.name
        db_user.email = user.email

        self.db.commit()
        return user

    def delete(self, user_id: int):
        db_user = self.db.query(UserModel).filter(UserModel.id == user_id).first()

        if db_user is None:
            raise ValueError(f"User with id {user_id} not found")

        self.db.delete(db_user)
        self.db.commit()