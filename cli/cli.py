from services.review_service import ReviewService
from services.flashcard_service import FlashcardService
from services.user_service import UserService

class Cli:

    def __init__(self, user_service: UserService, flashcard_service: FlashcardService,
                 review_service: ReviewService):
        self.user_service = user_service
        self.flashcard_service = flashcard_service
        self.review_service = review_service

    def run(self):

        while True:
            self.show_menu()
            choice = input("Choose an option: ").strip()

            if choice == "3":
                print("Goodbye!")
                break

            if choice == "1":
                print("Register")
            elif choice == "2":
                print("Login")
            else:
                print("Invalid menu option.")
               

    def show_menu(self):
        print("1) Register")
        print("2) Login")
        print("3) Exit")

    def user_register(self):
            print("user_register")
            # _user_register()
         
    def user_login(self):
        print("user_login")
        # _user_login()
        self.show_user_dashbord()
     
    def show_user_dashboard(self):

        while True:
            print("1) Show Box")
            print("2) Add Card")
            print("3) Modify Card")
            print("4) Review Cards")
            print("5) Logout")

            choice = input("Choose an option: ").strip()

            if choice == "5":
                print("Logged out.")
                break

            elif choice == "1":
                print("Show Box")

            elif choice == "2":
                print("Add Card")

            elif choice == "3":
                print("Modify Card")

            elif choice == "4":
                print("Review Cards")

            else:
                print("Invalid menu option.")
            
        
    

    

            


