import bcrypt

def authenticate():
    while True:
        account = input("Do you have an account? (yes/no): ")

        if account == "no":
            sign_up()

        user_id = input("Enter user ID: ")
        password = input("Enter password: ")

        file = open("users.csv", "r")

        for line in file:
            user = line.strip().split(",")

            if user[0] == user_id and bcrypt.checkpw(password.encode('utf-8'), user[1].encode('utf-8')):
                file.close()
                print("Login successful")
                return user_id

        file.close()
        print("Login failed")

authenticate()
