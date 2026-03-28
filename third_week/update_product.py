def u_product():
    # Local import to access the shared inventory list
    from add_product import inventory 
    
    # Ask the user which product to search for
    looking = input("Which product do you want to update?: ").lower()
    
    # Flag to track if we found at least one match
    found = False

    # Iterate through every dictionary in the list
    for product in inventory:
        # Check if the 'name' key matches the user's input
        if product['name'].lower() == looking:
            found = True
            print(f"Current details: {product}")
            
            # Request new data from the user
            new_name = input("New name (Press Enter to skip): ")
            new_price = input("New price (Press Enter to skip): ")
            new_quantity = input("New quantity (Press Enter to skip): ")

            # Update the dictionary keys only if input is not empty
            if new_name:
                product['name'] = new_name
            if new_price:
                product['price'] = new_price
            if new_quantity:
                product['quantity'] = new_quantity
            
            print("Product successfully updated!")

    # If the loop finishes and 'found' is still False, show the error
    if not found:
        print("The item entered does not exist, update failed.")
 
