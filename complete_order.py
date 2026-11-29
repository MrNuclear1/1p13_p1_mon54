import random
import turtle
tax_rate = 0.13
orders_file = "orders.csv"

def complete_order(userid, product_list):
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

    file = open("orders.csv",'w')
    file.write(line + "\n")
    file.close

    count = 0
    file = open("orders.csv",'r')
    for row in file:
        if row.split(",")[0].strip() == str(userid):
            count += 1
    file.close()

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
    screen.exitonclick()

#test
orders = [["Notesbook",4.50],["Pen",1.25],["Backpack",39.99]]
complete_order("user123", orders)
