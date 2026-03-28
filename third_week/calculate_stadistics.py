from add_product import inventory

def calculate():
    total_cost=0

    for p in inventory:
        total_cost += p["total"]

    print("="*30)
    print(f"The total cost of all products entered today is: {total_cost}")
    print("="*30)