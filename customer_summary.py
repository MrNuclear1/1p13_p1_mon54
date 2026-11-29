def customer_summary(userid):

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
