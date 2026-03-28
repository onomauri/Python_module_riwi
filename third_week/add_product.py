inventory=[]

def add_product():
    selection =""
    while selection != "yes":
        name = input("Enter the name of the product:").lower()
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
        product={
            "name": name,
            "price": price,
            "quantity":quantity,
            "total":subtotal
        }
        inventory.append(product)
        print("="*30)
        print("Product successfully added to inventory.")
        print("="*30)


#{"nombre": str, "precio": float, "cantidad": int}