from add_product import add_product
from show_inventory import show_inventory
from menu import the_menu
from calculate_stadistics import calculate
from search_product import s_inventory
from update_product import u_product
from delete_product import d_product
from save_csv import s_csv
from load_csv import l_csv

"""
Import section.
We import here all different features to be able to run them 
"""

exit= "" #variable will help us get out of the loop or still there 

while exit != "yes":
    try:
        the_menu()

        menu= int(input("Enter an option:") )
        if menu == 1:
            add_product()
        elif menu == 2:
            show_inventory()
        elif menu==3:
            s_inventory()

        elif menu==4:
            u_product()
        
        elif menu==5:
            d_product()

        elif menu==6:
            calculate()

        elif menu == 7:
            s_csv()

        elif menu == 8:
            l_csv()    

        elif menu==9:
            exit="yes"
        else:
            print("The option entered does not exist.")    
    except:
        print("Error: Invalid value entered try a numerical value next time.")

print("Thanks for use the sytem, see you next time!")
