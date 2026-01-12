#main program by integrating all 5 use cases 

from USECASE1 import AdminLogin
from USECASE2 import entry_credentials
from USECASE3 import LoadingTicket,ManagingTicket,TicketOutput
from USECASE4 import AdminMode
from USECASE5 import PurchaseHistory,Checkout

FILE_PATH = "mobile_products_cleaned_v2.csv"

def load_ticket_system():

    loader = LoadingTicket(FILE_PATH)                 #LOADING TICKET
    tickets = loader.access_csv()                     

    manager = ManagingTicket(tickets)               
    manager.grouping_category()                        #GROUPS BY CATEGORY
    manager.sorting_inside_category()                  #DISPLAYS THE TICKETS FROM THE CATEGORY YOU SELECTED

    output = TicketOutput(manager)
    return loader, manager, output


def user_mode():
    
    print("========| USER MODE |==========")
    
    user = entry_credentials()
    user.register()                                 # REGISTERING AND SENDING EMAIL TO USER
    user.sent_email()

    
    loader, manager, output = load_ticket_system()  #LOADING TICKET SYSTEM


    history = PurchaseHistory()
    checkout = Checkout(manager, output, history)   #CHECKOUT SECTION
    checkout.buy_ticket()

def admin_mode():
    print("===== ADMIN MODE =====")

    login = AdminLogin("username", "password")
    if not login.login():
        return

    loader, manager, output = load_ticket_system()

    admin = AdminMode(manager, loader)
    admin.EditTicket()


def main():                                                               # main menu
    while True:
        print("===========| WELCOME TO NCTX |============ ")
        print("==========| MAIN MENU |==========")
        print("1. User Mode")
        print("2. Admin Mode")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            user_mode()

        elif choice == "2":
            admin_mode()

        elif choice == "3":
            print("Goodbye!")
            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
