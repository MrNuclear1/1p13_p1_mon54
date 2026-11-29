def lookup_products(products):
    """Function uses a list of products as a parameter, retireves the prices and returns a 2D list with the product and price, or outputs an error message if a product is invalid. """

    list=[]

    # products= scan_barcode()
    products = products.split(' ')

    for i in products:

        item_found = False

        file = open('products.csv', 'r')

        for line in file:
            item = line.split(',')

            product=item[0]
            price = item[1]

            if i == product:
                list.append([product, float(price)])

                item_found = True

        file.close()

        if item_found == False:
            print(i, 'does not exist')

    return list

#testing
products= 'Sponge Bottle Rook'

list = lookup_products(products)
print(list)
