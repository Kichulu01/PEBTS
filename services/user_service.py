import uuid
from repositories.user_repo import UserRepository


class UserService:

    @staticmethod
    def create_user():
        print("\n--- Add a New User ---")

        firstName = input("First Name: ").strip()
        email = input("Enter Email: ").strip()
        mobileNumber = input("Enter Mobile Number: ").strip()

        # loginId is same as email
        loginId = email

        # Validation
        if UserRepository.email_exists(email):
            print("❌ Email already exists")
            return

        if UserRepository.mobile_exists(mobileNumber):
            print("❌ Mobile number already exists")
            return

        # Generate UUID
        userId = str(uuid.uuid4())

        # Insert user
        UserRepository.insert_user(
            userId,
            firstName,
            loginId,
            mobileNumber,
            email
        )

        print("✅ User created successfully!\n")