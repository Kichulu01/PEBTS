from database.connection import Database

class UserRepository:
    @staticmethod
    def insert_user(userId,firstName,loginId,mobileNumber,email):
        with Database() as db:
            sql = """ insert INTO users (userId,firstName,loginId,mobileNumber,email) values (%s, %s, %s, %s, %s) """
            db.execute(sql, (userId,firstName,loginId,mobileNumber,email))

    @staticmethod
    def email_exists(email):
        with Database() as db:
            db.execute("SELECT 1 FROM Users WHERE email = %s", (email,))
            return db.fetchone() is not None

    @staticmethod
    def mobile_exists(mobileNumber):
        with Database() as db:
            db.execute("SELECT 1 FROM Users WHERE mobileNumber = %s", (mobileNumber,))
            return db.fetchone() is not None

    @staticmethod
    def login_exists(loginId):
        with Database() as db:
            db.execute("SELECT 1 FROM Users WHERE loginId = %s", (loginId,))
            return db.fetchone() is not None

    @staticmethod
    def get_all_users():
        with Database() as db:
            db.execute("""
                SELECT userId, firstName, loginId, mobileNumber, email
                FROM Users
                WHERE status = 0
            """)
            return db.fetchall()