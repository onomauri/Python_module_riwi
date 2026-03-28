def d_product():
    #Local import to access the shared inventory list
    from add_product import inventory
    
    #Ask the user which product they want to remove
    looking = input("Which product do you want to delete?: ").lower()
    
    #Flag to track if we found the item
    found = False
    
    #create a temporary list to store items that match
    #This avoids errors while iterating over the main list
    items_to_remove = []

    #First loop: Find all matching products
    for product in inventory:
        if product['name'].lower() == looking:
            items_to_remove.append(product)
            found = True

    #Second loop: Remove the identified products from the original inventory
    for item in items_to_remove:
        inventory.remove(item)
        print(f"Product '{item['name']}' has been deleted.")

    #If the flag is still False, the item wasn't in the list
    if not found:
        print("The item entered does not exist, nothing was deleted.")

