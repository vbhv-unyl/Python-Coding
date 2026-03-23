from dataclasses import dataclass


@dataclass
class User:
    """Domain entity representing a user."""
    id: int | None
    name: str
    email: str