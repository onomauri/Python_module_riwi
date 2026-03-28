from add_product import products

def calculate():
    total_cost=0     # Variable to keep track of the accumulated total cost

    # Iterate through each dictionary 'p' in the products list
    for p in products:
        total_cost += p["total"]         # Add the 'total' value of each product to our running total

    print("="*30)
    print(f"The total cost of all products entered today is: {total_cost}")    # Display the final sum of all products calculated during the loop
    print("="*30)