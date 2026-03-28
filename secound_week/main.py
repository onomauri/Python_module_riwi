from menu import *
from add_product import *
from calculate_stadistics import *
from show_inventory import *
# Import all functions from the different modules


exit="" # Variable used as a flag to control the main while loop

try:
    while exit != "yes":     # Main execution loop: continues until 'exit' is set to "yes"
        menu=f_menu()

        if menu == 1:
            add_product()

        elif menu == 2:
            show_iventory()
        
        elif menu == 3:
            calculate()

        elif menu == 4:
            exit = "yes"
        else:
            print("="*30)
            print("The option entered does not exist, try again.")
            print("="*30)
except ValueError:     # Safety: Catches errors if the user enters letters instead of numbers
        print("Error: Invalid value was entered.")

# Final message displayed after exiting the loop
print("Thanks for use the program see you next time!")
