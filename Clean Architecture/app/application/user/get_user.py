from app.domain.repositories.user_repository import UserRepository


class GetUserUseCase:
    """Use case for retrieving a user by ID."""

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: int):
        return self.user_repository.get_by_id(user_id)