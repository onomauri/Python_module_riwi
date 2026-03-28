from add_product import products

def show_iventory():
    if not products:     # Check if the list is empty (pythonic way: "if not list")
            print("="*30)
            print("There is not product yet.")             # Notify the user that no products have been registered yet
            print("="*30)

    else:
        print("Entered products:")
        print("="*30)
        for p in products:         # Iterate through each dictionary 'p' inside the products list
            print(f"\nName of the Product: {p['name']}| Price:{p['price']}| Quantity: {p['quantity']}\n")
        print("="*30)
