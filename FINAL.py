"""ENG 1P13 - Robotic End Effector System

Team Members:
    Yusuf Pasha (400684246)
    Kaifan Xu (400628394) 
    Harshaan Randhawa (400709531) 
    Leen Al Halabi (400711191) 
    Becky Fang (400696606)

This program manages automates warhouse orders using a Q-Arm. 
It allows users to register and log in, scans product barcodes, 
retrieves product prices, packs products, creates invoices, and 
tracks customer order histories. 
"""

##IMPORTS
import bcrypt
import time
import random
import turtle

##FUNCTIONS


def password_is_strong(password):
    """Check whether a password satisfies the five strength requirements.

    Author: Kaifan Xu
    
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


def sign_up():
    """Create a warehouse account with a unique user ID and a strong password.

    Author: Kaifan Xu 
    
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


def authenticate():
    """Authenticates an existing user or allows a new user to create an account
    
    Author: Yusuf Pasha
    
    Parameters: None
    Input: User ID and Password
    Output: Login success or failure message
    Returns: User ID after successful authentification
    """

    #Creates a users.csv if it does not exist.
    file=open("users.csv", "a")
    file.close()

    while True:
        account = input("Do you have an account? (yes/no): ")

        #if the user doesnt have an account we call signup to remedy that
        if account == "no":
            sign_up()

        user_id = input("Enter user ID: ")
        password = input("Enter password: ")

        #opens the csv database in read mode because we are not writing, only checking for matches
        file = open("users.csv", "r")

        #parses through the lines, seperating user names and hashed passwords
        for line in file:
            user = line.strip().split(",")

            if user[0] == user_id and bcrypt.checkpw(password.encode('utf-8'), user[1].encode('utf-8')):
                # checks if the username inputed matches with the username in the csv
                # then checks if the password inputed matches the stored password hash (after running through the encryption algorithm)
                file.close()
                print("Login successful")
                return user_id

        file.close()
        print("Login failed")


def lookup_products(products):
    """Finds the prices of scanned products using the products.csv file
    
    Author: Leen Al Halabi
    
    Parameters: 
        Products: String of product names seperated by spaces
    Input: Product information from products.csv
    Output: Warning message for products not found
    Returns: 2D list containing product names and prices
    """

    #creates an empty list for products and prices to be added in
    list=[]

    products = products.split(' ')

    for i in products:

        #set variable for if an item is found to be false
        item_found = False

        file = open("products.csv", 'r')

        for line in file:
            #goes through each line in the file and sperates the products from their prices
            item = line.split(',')

            #the product is the first element in the list
            product=item[0]
            #the price is the second element in the list
            price = item[1]

            #checks is the item ordered is a valid product before adding it to the list
            if i == product:
                list.append([product, float(price)])

                item_found = True

        file.close()

        #prints an error message is the item is an invalid object
        if item_found == False:
            print(i, 'does not exist')

    #returns the list with the products name and price
    return list


def complete_order(userid, product_list):
    """Calculated the order total, generates an invoice, and saves the order information
    
    Author: Becky Fang
    
    Parameters: 
        userid: ID of user
        product_list: 2D list of product names and prices
    Input: None
    Output: Displays an invoice and updates orders.csv
    Returns: None
    """

    #Calculates total
    subtotal = 0 #initializes
    for name, price in product_list:
        subtotal += float(price)
    discount_num = random.randint(5,50)
    discount = subtotal * discount_num / 100
    tax = (subtotal - discount) * tax_rate
    total = subtotal - discount + tax

    #Adds order to order.csv
    line = f"{userid},{total:.2f}"
    for name, price in product_list:
        line += "," + name

    file = open("orders.csv",'a')
    file.write(line + "\n")
    file.close

    count = 0
    file = open("orders.csv",'r')
    for row in file:
        if row.split(",")[0].strip() == str(userid):
            count += 1
    file.close()

    #Set up of turtle screen for reciept
    height = 330 + 25 * len(product_list)
    screen = turtle.Screen()
    screen.setup(460, height + 40)
    screen.bgcolor("lightgray")
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    font = ("Times New Roman", 12, "normal")
    bold = ("Times New Roman", 13, "bold")
    left = -160
    right = 160
    top = height / 2

    #white paper
    t.goto(-180, top)
    t.fillcolor("white")
    t.begin_fill()
    t.pendown()
    for _ in range(2):
        t.forward(360)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()
    t.penup()


    #Texts
    rows = [("CENTER","ORDER RECEIPT","black"),("CENTER",f"Customer: {userid}","black"),("LINE","","black")]
    for name, price in product_list:
        rows.append((name,f"${float(price):.2f}","black"))
    rows.append(("LINE","","black"))
    rows.append(("Subtotal",f"${subtotal:.2f}","black"))
    rows.append((f"Discount({discount_num}%)", f"-${discount:.2f}","green"))
    rows.append((f"Tax({tax_rate:.0%})",f"${tax:.2f}","black"))
    rows.append(("LINE","","black"))
    rows.append(("TOTAL",f"${total:.2f}","black"))
    rows.append(("CENTER","Thank you!","darkblue"))
    rows.append(("CENTER",f"You have placed {count} order(s) so far.","darkblue"))

    y = top - 35
    #Placement of titles and subtitles
    for label, amount, color in rows:
        t.color(color)
        if label == "LINE":
            t.goto(left, y + 10)
            t.pendown()
            t.goto(right, y + 10)
            t.penup()
            y -= 15
        elif label == "CENTER":
            t.goto(0,y)
            t.write(amount, align="center",font=font)
            y -= 25
        else:
            style = bold if label == "TOTAL" else font
            t.goto(left,y)
            t.write(label,font=style)
            t.goto(right,y)
            t.write(amount,align="right",font=style)
            y -= 25


def customer_summary(userid):
    """Displays a summary of the customer's previous orders and total spending.
    
    Author: Harshaan Randhawa
    
    Parameters:
        userid: ID of user
    Input: Previous order records from orders.csv
    Output: Formatted order history and spending summary
    Returns: None
    """

    # Initialize variables and lists
    total_spent = 0
    order_count = 0
    product_names = []
    product_counts = []

    # Open the orders file
    file = open("orders.csv", "r")

    # Go through each order
    for line in file:
        order = line.strip().split(",")

        # Check if the order belongs to the user
        if order[0] == userid:

            # Update the number of orders and total spent
            order_count += 1
            total_spent += float(order[1])

            # Go through the products in the order
            for product in order[2:]:

                # Update quantity if product already exists
                if product in product_names:
                    index = product_names.index(product)
                    product_counts[index] += 1

                # Add new product to the lists
                else:
                    product_names.append(product)
                    product_counts.append(1)

    # Close the file
    file.close()

    # Print the customer summary
    print("=" * 42)
    print(f"{'CUSTOMER ORDER SUMMARY':^42}")
    print("=" * 42)
    print(f"{'Customer ID:':<25}{userid:>17}")
    print(f"{'Number of orders:':<25}{order_count:>17}")
    amount = f"${total_spent:.2f}"
    print(f"{'Total spent:':<25}{amount:>17}")
    print("-" * 42)

    # Print product names and quantities
    print(f"{'Product':<30}{'Quantity':>12}")
    print("-" * 42)

    for i in range(len(product_names)):
        print(f"{product_names[i]:<30}{product_counts[i]:>12}")

    print("=" * 42)

def main():
    """Controls the warehouse ordering process by connecting authentification, 
    barcode scanning, product lookup, packing, and order completion.
    
    Parameters: None
    Input: Customer responses and function return values
    Output: Coordinates orders and displayes order summaries
    Returns: None
    """

    #log in or sign up
    userid=authenticate()

    #ask if customers wants to place an order
    order=input('Would you like to make an order? y/n: ')
    order=order.lower()

    while "y" in order:
        #Scan products
        products=scan_barcode()

        #Find prices for scanned products
        product_list=lookup_products(products)

        #Pack the products
        pack_products(product_list)

        #Print invoice and save the order
        complete_order(userid, product_list)

        #Ask if they want to order again
        order=input('Would you like to make another order? y/n')
        order=order.lower()
        products=scan_barcode()

    #Show order history when the customer is done
    customer_summary(userid)


def pack_products(product_list):
    """Controls the Q-Arm to move scanned products into their assigned shipping locations.
    
    Parameters:
        product_list: 2D list of product names and prices
    Input: None
    Output: Q-Arm movement commands
    Returns: None
    """

    for i in (product_list):
        current_product = (i[0])
        time.sleep(1)
        print(i[0])

        if current_product == "Sponge":
            arm.home()
            sleep(1)
            arm.rotate_gripper(-2000)
            sleep(1)
            arm.rotate_wrist(158)
            arm.rotate_gripper(1080)
            sleep(1)
            arm.set_arm_position([0.6576581522200089, 0.2683558926818216, 0.24587987044068113])
            sleep(1)
            arm.set_arm_position([0.679381689098149, 0.2204564120844092, 0.17231295443024297])
            sleep(1)
            arm.rotate_gripper(-1080)
            sleep(1)
            arm.rotate_shoulder(-20)
            sleep(1)
            #BASKET
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            sleep(1)
            arm.rotate_gripper(1080)
            sleep(1)

        elif current_product == "Bottle":
            arm.home()
            arm.rotate_gripper(-2000)
            arm.rotate_wrist(-159)
            arm.rotate_gripper(420)
            arm.set_arm_position([0.7032788836876254, 0.057860788542007394, 0.25576849644742444])
            arm.rotate_base(2)
            arm.rotate_shoulder(3)
            arm.rotate_gripper(-480)
            arm.rotate_shoulder(-15)
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            arm.rotate_base(-5)
            arm.rotate_gripper(1080)

        elif current_product == "Rook":
            arm.home()
            arm.rotate_gripper(-2000)
            arm.rotate_wrist(-159)
            arm.rotate_gripper(420)
            arm.set_arm_position([0.7033, 0.0079, 0.2558])
            arm.rotate_base(2)
            arm.rotate_shoulder(3)
            arm.rotate_gripper(-480)
            arm.rotate_shoulder(-15)
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            arm.rotate_base(-5)
            arm.rotate_gripper(1080)

        elif current_product == "D12":
            arm.home()
            arm.rotate_gripper(-2000)
            arm.rotate_wrist(-159)
            arm.rotate_gripper(420)
            arm.set_arm_position([0.7033, -0.0421, 0.2558])
            arm.rotate_base(2)
            arm.rotate_shoulder(3)
            arm.rotate_gripper(-480)
            arm.rotate_shoulder(-15)
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            arm.rotate_base(-5)
            arm.rotate_gripper(1080)


        elif current_product == "WitchHat":
            arm.home()
            arm.rotate_gripper(-2000)
            arm.rotate_wrist(-159)
            arm.rotate_gripper(420)
            arm.set_arm_position([0.7033, -0.0921, 0.2558])
            arm.rotate_base(2)
            arm.rotate_shoulder(3)
            arm.rotate_gripper(-480)
            arm.rotate_shoulder(-15)
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            arm.rotate_base(-5)
            arm.rotate_gripper(1080)

        elif current_product == "Bowl":
            arm.home()
            arm.rotate_gripper(-2000)
            arm.rotate_wrist(-159)
            arm.rotate_gripper(420)
            arm.set_arm_position([0.7033, -0.1421, 0.2558])
            arm.rotate_base(2)
            arm.rotate_shoulder(3)
            arm.rotate_gripper(-480)
            arm.rotate_shoulder(-15)
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            arm.rotate_base(-5)
            arm.rotate_gripper(1080)

        else:
            print("Product destination not found :(")


##CONSTANTS
USERS_FILENAME = "users.csv"
CSV_UNSAFE_CHARACTERS = ',"\r\n'
MINIMUM_PASSWORD_LENGTH = 6
PASSWORD_SYMBOLS = "!.@#$%^&*()_[]"
BCRYPT_MAX_PASSWORD_BYTES = 72  # bcrypt limits bytes, which can outnumber characters.
tax_rate = 0.13
orders_file = "orders.csv"

##MAIN CODE
main()




