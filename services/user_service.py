from domain.entities.user import User
from repositories.user_repository import UserRepository
from session import Session

class UserService:
    
    def __init__(self, session: Session, user_repository: UserRepository):
        self.session = session 
        self.user_repository = user_repository

    def _validate_credentials(self, username: str, password: str) -> None:
    
        if not username.strip() or not username:
            raise ValueError("Username cannot be empty")

        if not password.strip() or not password:
            raise ValueError("Password cannot be empty")
    

    def register(self, username: str, password: str) -> User:

        self._validate_credentials(username, password)

        existing_user = self.user_repository.get_by_username(username)

        if existing_user is not None:
            raise ValueError("Username already exists")
        
         
        user = User(username, password)
        return self.user_repository.add(user)
         

    def login(self, username: str, password: str) -> User:

        self._validate_credentials(username, password)        

        user = self.user_repository.get_by_username(username)
        if user is None:
            raise ValueError("User does not exist")

        if user.password != password:
            raise ValueError("Incorrect password")
        
        self.session.start(user)    

        return user

    def logout(self) -> None:
        
        if not self.session.is_authenticated:
            raise ValueError("No user is logged in")
        
        self.session.end()



    
