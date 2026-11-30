from domain.entities.user import User
from psycopg import Connection
class UserRepository:

    def __init__(self, connection: Connection):
        self.connection = connection
         

    def add(self, user: User) -> User:
        pass    

    def get_by_user_id(self, id: int)-> User | None:
        pass

    def get_by_username(self, username: str) -> User | None:
        pass

     

     
