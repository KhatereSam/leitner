from domain.entities.user import User
class Session:

    def __init__(self):
        self.current_user = None

    def start(self, user: User) -> None:
        self.current_user = user

    def end(self) -> None:
        self.current_user = None

    @property
    def is_authenticated(self) -> bool:        
        return self.current_user is not None