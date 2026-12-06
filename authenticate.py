"""
Yusuf Pasha
400684246

This program is meant to authenticate a users account by comparing their entered credentials,
with the stored account information in the CSV file. When checking passwords, it uses the bcrypt library, 
to check the encrypted password against the encrpyted version of the inputed password, 
by running the inputed plain text password through the encrpytion algorithm, and then checking for a matching hash 
If a user has no account it will redirect them to the signup function
"""


import bcrypt

def authenticate():
    """
    Authenticates users based on their ID and Password

    Takes no parameters
    Returns the user ID as a str iff the user succsefully authenticates
    outputs username and password prompts, and succsess/fail messages
    """
    while True:
        account = input("Do you have an account? (yes/no): ")

        #if the user doesnt have an account we call signup to remedy that
        if account == "no":
            sign_up()

        user_id = input("Enter user ID: ")
        password = input("Enter password: ")

        file = open("users.csv", "r")
        #opens the csv database in read mode because we are not writing, only checking for matches

        for line in file:
            user = line.strip().split(",")
            #parses through the lines, seperating user names and hashed passwords

            if user[0] == user_id and bcrypt.checkpw(password.encode('utf-8'), user[1].encode('utf-8')):
                # checks if the username inputed matches with the username in the csv
                # then checks if the password inputed matches the stored password hash (after running through the encryption algorithm)
                file.close()
                print("Login successful")
                return user_id

        file.close()
        print("Login failed")

authenticate()
