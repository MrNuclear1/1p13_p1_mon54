
def main():
    """blah blah"""
    
    #if authenticate doesnt return user id??
    userid=authenticate()
    
    order=input('order? y/n ')
    order=order.lower()
    
    while "y" in order:
        products=scan_barcode()
        product_list=lookup_products(products)
        
        pack_products(product_list)
        
        complete_order(userid, product_list)
        
        order=input('more order? y/n')
        order=order.lower()
    customer_summary(user_id)
