from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.infrastructure.database.session import SessionLocal
from app.infrastructure.repositories.user_repository import SQLUserRepository
from app.application.user.create_user import CreateUserUseCase
from app.schemas.user_schema import UserCreate

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/users")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    """Create a new user."""
    repo = SQLUserRepository(db)
    usecase = CreateUserUseCase(repo)

    return usecase.execute(payload.name, payload.email)