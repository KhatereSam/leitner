from domain.entities.user import User
from repositories.flashcard_repository import FlashcardRepository
from session import Session

class UserService:
    
    def __init__(self, session: Session, user_repository: FlashcardRepository):
        self.session = session 
        self.repository = user_repository

    def register(self, username: str, password: str) -> User:
        pass

    def login(self, username: str, password: str) -> User:
        pass

    def logout(self) -> None:
        pass