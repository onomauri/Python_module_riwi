# save_csv.py
import csv

def s_csv():
    # Local import to get the current state of the inventory list
    from add_product import inventory
    
    # Define the name of the file where the data will be stored
    file_name = "inventory.csv"

    # Check if the inventory is empty before trying to save
    if not inventory:
        print("The inventory is empty. There is nothing to save.")
    else:
        # Get the headers (column names) from the keys of the first dictionary
        # Example: ['name', 'price', 'quantity']
        headers = inventory[0].keys()

        try:
            # Open the file in write mode ('w'). 
            # 'newline=""' prevents extra blank lines on some operating systems.
            with open(file_name, mode='w', newline='') as file:
                # Create a DictWriter object using the headers found
                writer = csv.DictWriter(file, fieldnames=headers)
                
                # Write the first row with the column names
                writer.writeheader()
                
                # Write all dictionaries from the list as rows in the CSV
                writer.writerows(inventory)
                
            print(f"Inventory successfully saved to {file_name}!")
            
        except Exception as e:
            # Catch any unexpected errors during the file writing process
            print(f"An error occurred while saving: {e}")


"""
little prectice.

import csv

items= ["buttle","chips","sugar"]

with open("history.txt","w") as file:
    for item in items:
        file.write(item+"\n")

with open("history.txt","r") as file:
    record=file.read()
    print(record)

"""    