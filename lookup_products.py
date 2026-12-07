def lookup_products(products):
    """Function uses a list of products as a parameter, retireves the prices and returns a 2D list with the product and price, or outputs an error message if a product is invalid. """

    #creates an empty list to add products and prices to
    list=[]     

    products= scan_barcode()
    #seperates each product 
    products = products.split(' ')

    for i in products:
        #set a variable for if an item is found to be false
        item_found = False

        file = open('products.csv', 'r')

        for line in file:
            #goes through each line in the file and seperates the products from the prices
            item = line.split(',')
            #the product is the first element in the list
            product=item[0]
            #the price is the second element in the list
            price = item[1]

            #checks if item ordered is a product in the file before adding it to the list
            if i == product:
                list.append([product, float(price)])

                item_found = True

        file.close()

        #prints and error message if the item is not a product in the file
        if item_found == False:
            print(i, 'does not exist')
            
    #returns the list with products name and price
    return list

#testing
products= 'Sponge Bottle Rook'

list = lookup_products(products)
print(list)
