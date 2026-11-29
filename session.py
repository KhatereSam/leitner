from domain.entities.user import User
class Session:

    def __init__(self):
        self.current_user = None

    def start(self, user: User) -> None:
        pass

    def end(self) -> None:
        pass

    @property
    def is_authenticated(self) -> bool:
        pass