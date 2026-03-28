
products =[] # List to store all product dictionaries

def add_product():
    selection ="" # Variable to control the loop status
    while selection != "yes": # Loop continues until the user explicitly types 'yes' to finish
        name = input("Enter the name of the product:")
        price = float(input("Enter the price of the product:"))
        while price <=0:
            print("Invalid price enter new value.")
            price = float(input("Enter the price of the product:"))
        quantity = int(input("Enter the quantity of the product:"))
        while quantity <=0:
            print("Have to enter at least 1 product.")
            price = float(input("Enter the price of the product:"))
        selection = input("Would you like to finsh enter 'yes' exit otherwize press a diferent key:").lower()
        subtotal=price*quantity
        product={         # Create a dictionary representing the product
            "name": name,
            "price": price,
            "quantity":quantity,
            "total":subtotal
        }
        products.append(product)
                # Visual confirmation for the user
        print("="*30)
        print("Product successfully added to inventory.")
        print("="*30)

