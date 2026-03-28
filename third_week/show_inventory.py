from add_product import inventory

def show_inventory():
    if not inventory:
            print("="*30)
            print("There is not product yet.")
            print("="*30)

    else:
        print("Entered products:")
        print("="*30)
        for p in inventory:
            print(f"\nName of the Product: {p['name']}| Price:{p['price']}| Quantity: {p['quantity']}\n")
        print("="*30)

