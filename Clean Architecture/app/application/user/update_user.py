from app.domain.repositories.user_repository import UserRepository


class UpdateUserUseCase:
    """Use case for updating an existing user."""

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: int, name: str, email: str):
        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise ValueError(f"User with id {user_id} not found")

        user.name = name
        user.email = email

        return self.user_repository.update(user)