class Cli:

    def __init__(self):
        pass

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
     
    def show_user_dashbord(self):
        print("1) Show Box")
        print("2) Add Card")
        print("3) Modify Card")
        print("4) Review Cards")
        print("5) Logout")
        
    

    

            


