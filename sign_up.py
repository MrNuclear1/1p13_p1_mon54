"""
Student name: kaifan Xu
Function name: sign_up.py
"""




import bcrypt


## Constants
USERS_FILENAME = "users.csv"
CSV_UNSAFE_CHARACTERS = ',"\r\n'
MINIMUM_PASSWORD_LENGTH = 6
PASSWORD_SYMBOLS = "!.@#$%^&*()_[]"
BCRYPT_MAX_PASSWORD_BYTES = 72  # bcrypt limits bytes, which can outnumber characters.


## Password Validation
def password_is_strong(password):
    """Check whether a password satisfies the five strength requirements.

    Parameters: password is the string to check.
    Input: None.
    Output: None.
    Return value: True if all five requirements are met, otherwise False.
    """
    if len(password) < MINIMUM_PASSWORD_LENGTH:
        return False

    has_uppercase = False
    has_lowercase = False
    has_digit = False
    has_symbol = False


    for character in password:
        if character.isalpha() and character.isupper():

            has_uppercase = True
        elif character.isalpha() and character.islower():
            has_lowercase = True

        elif character.isdigit():
            has_digit = True
        elif character in PASSWORD_SYMBOLS:
            has_symbol = True

    return has_uppercase and has_lowercase and has_digit and has_symbol


## Account Registration
def sign_up():
    """Create a warehouse account with a unique user ID and a strong password.

    Parameters: None.
    Input: A user ID and password from the keyboard and records from users.csv,
        if the file exists.
    Output: Prints a result. On success, appends the ID and its bcrypt hash to
        users.csv, creating the file if needed.
    Return value: None.
    """
    # Input
    user_id = input("Enter a user ID: ").strip()
    password = input("Enter a password: ")

    # Validate credentials
    if user_id == "" or password == "":
        print("User ID and password cannot be empty.")
        return None
    for character in user_id:
        if character in CSV_UNSAFE_CHARACTERS:
            print("User IDs cannot contain commas, double quotes, or line breaks.")
            return None
    if not password_is_strong(password):
        print("Use at least " + str(MINIMUM_PASSWORD_LENGTH)+ " characters with an uppercase letter, a lowercase letter, " "a digit, and one of these symbols: " + PASSWORD_SYMBOLS)
        return None

    password_bytes = password.encode("utf-8")
    if len(password_bytes) > BCRYPT_MAX_PASSWORD_BYTES:
        print("Password exceeds bcrypt's " + str(BCRYPT_MAX_PASSWORD_BYTES)
              + "-byte UTF-8 limit.")
        return None

    # Check existing records
    users_file = open(USERS_FILENAME, "a")
    users_file.close()
    users_file = open(USERS_FILENAME, "r", encoding="utf-8")



    last_line = ""
    if users_file is not None:
        for line in users_file:
            last_line = line
            if line.strip() == "":
                continue


            fields = line.split(",")


            if len(fields) != 2 or '"' in line:
                users_file.close()
                print("users.csv must contain two unquoted fields per record.")
                return None


            if fields[0] == user_id:
                users_file.close()
                print("That user ID already exists.")
                return None
        users_file.close()


    hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")
    new_record = user_id + "," + hashed_password + "\n"


    if last_line != "" and last_line[-1] != "\n":
        new_record = "\n" + new_record

    users_file = open(USERS_FILENAME, "a", encoding="utf-8")
    users_file.write(new_record)
    users_file.close()


    print("Account created successfully.")
    return None



sign_up()
















