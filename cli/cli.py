
from services.review_service import ReviewService
from services.flashcard_service import FlashcardService
from services.user_service import UserService
from domain.enums.slot import Slot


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

            if choice == "1":
                self.user_register()
            elif choice == "2":
                self.user_login()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid menu option.")

    def show_menu(self):
        print("1) Register")
        print("2) Login")
        print("3) Exit")

    def user_register(self):
        username = input("Input username: ").strip()
        password = input("Input password: ")

        try:
            user = self.user_service.register(username, password)
            print(f"Registration successful: {user.username}")
        except ValueError as error:
            print(error)

    def user_login(self):
        username = input("Input username: ").strip()
        password = input("Input password: ")

        try:
            user = self.user_service.login(username, password)
            print(f"Welcome {user.username}")
            self.review_service.move_overdue_cards_back()
            self.show_user_dashboard()
        except ValueError as error:
            print(error)

    def show_user_dashboard(self):

        while True:
            print("\n1) Show Box")
            print("2) Add Card")
            print("3) Modify Card")
            print("4) Review Cards")
            print("5) Logout")

            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.show_box()
            elif choice == "2":
                self.add_card()
            elif choice == "3":
                self.modify_card()
            elif choice == "4":
                self.review_cards()
            elif choice == "5":
                try:
                    self.user_service.logout()
                    print("Logged out.")
                    break
                except ValueError as error:
                    print(error)
            else:
                print("Invalid menu option.")

    def show_box(self):
        try:
            summary = self.flashcard_service.get_box_summary()

            for slot, count in summary.items():
                print(
                    f"Slot {slot.slot_number} | "
                    f"Review interval: {slot.interval_days} days | "
                    f"Number of cards: {count}"
                )
        except ValueError as error:
            print(error)

    def add_card(self):
        question = input("Input question: ").strip()
        answer = input("Input answer: ").strip()

        try:
            self.flashcard_service.add(question, answer)
            print("Flashcard added successfully!")
        except ValueError as error:
            print(error)

    def modify_card(self):
        try:
            card_id = int(input("Input card ID: ").strip())
            question = input("Input new question: ").strip()
            answer = input("Input new answer: ").strip()

            self.flashcard_service.edit_card(card_id, question, answer)
            print("Flashcard updated successfully!")

        except ValueError as error:
            print(error)

    def review_cards(self):
        try:
            due_cards = self.review_service.get_due_cards_summary()

            print("\n--- Due Cards ---")

            for slot, count in due_cards.items():
                print(
                    f"Slot {slot.slot_number} | "
                    f"Review every {slot.interval_days} days | "
                    f"Due cards: {count}"
                )

            slot_number = int(input("Select a slot: ").strip())

            slot = next(
                (
                    item for item in Slot
                    if item.slot_number == slot_number
                ),
                None
            )

            if slot is None:
                print("Invalid slot number.")
                return

            flashcard = self.review_service.get_random_card(slot)

            if flashcard is None:
                print("No cards available for review in this slot.")
                return

            print(f"\nQuestion: {flashcard.question}")
            input("Press Enter to reveal the answer")
            print(f"Answer: {flashcard.answer}")

            choice = input("Did you learn this card? (yes/no): ").strip().lower()

            if choice == "yes":
                is_learned = True
            elif choice == "no":
                is_learned = False
            else:
                print("Invalid choice.")
                return

            self.review_service.submit_review(flashcard.id, is_learned)
            print("Review submitted successfully!")

        except ValueError as error:
            print(error)
