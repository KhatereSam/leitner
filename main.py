from cli.cli import Cli
from session import Session
from database.database_initializer import DatabaseInitializer

from repositories.user_repository import UserRepository
from repositories.flashcard_repository import FlashcardRepository

from services.user_service import UserService
from services.flashcard_service import FlashcardService
from services.review_service import ReviewService

def main():        
    database_initializer = DatabaseInitializer()
    database_initializer.create_database_if_not_exists() 
    # connection = None

    # try:
        # connection = database_initializer.connect()
        # user_repository = UserRepository(connection)
        # flashcard_repository = FlashcardRepository(connection)   
    user_repository = UserRepository()
    flashcard_repository = FlashcardRepository()     
    
    session = Session()
    user_service = UserService(session, user_repository)
    flashcard_service = FlashcardService(session, flashcard_repository)
    review_service = ReviewService(session, flashcard_repository)
    
    cli = Cli(user_service, flashcard_service, review_service)
    cli.run()
    # finally:
    #     if connection is not None:
    #         connection.close()

if __name__ == "__main__":
    main()