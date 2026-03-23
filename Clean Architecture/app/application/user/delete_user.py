from app.domain.repositories.user_repository import UserRepository


class DeleteUserUseCase:
    """Use case for deleting a user by ID."""

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: int):
        self.user_repository.delete(user_id)