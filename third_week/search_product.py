
def s_inventory():
    # Import the list 
    from add_product import inventory
    
    looking = input("Which product are you looking for?: ").lower()
    
    # Create the “flag” (we start by assuming it does NOT exist)
    found = False 

    # Let's go through the entire list
    for product in inventory:
       # IMPORTANT: ‘product’ is a dictionary; we access the ‘name’ key
        if product['name'].lower() == looking:
            print(f"Product found: {product}")
            found = True # Marcamos que sí lo encontramos
            
    #At the end of the for loop do we check the flag
    if not found:
        print("The item entered does not exist.")

