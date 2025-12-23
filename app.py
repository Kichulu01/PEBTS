from services.user_service import UserService


def admin_menu():
    print("""
==============================
        ADMIN PANEL
==============================
1. Add User
2. View Users
3. Exit
""")


def start_admin():
    while True:
        admin_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            UserService.create_user()

        elif choice == "2":
            UserService.show_users()

        elif choice == "3":
            print("Exiting Admin Panel...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    start_admin()
