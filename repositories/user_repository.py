from domain.entities.user import User
class UserRepository:

    def add(self, user: User) -> User:
        pass    

    def get_by_id(self, id: int)-> User | None:
        pass

    def get_by_username(self, username: str) -> User | None:
        pass

     

     
