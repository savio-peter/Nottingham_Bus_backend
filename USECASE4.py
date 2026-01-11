#making a class so that admin can edit the price and store it

class AdminMode():
    

    def __init__(self,manager,loader):
        self.manager = manager
        self.loader = loader

    
    def Display_All_Ticket(self):
        print("========| ALL TICKETS |=======")
        for i , ticket in enumerate(self.manager.tickets , start=1):
            print(f"{i}.   {ticket.name}  ->  {ticket.price}")


    def EditTicket(self):
        try: 
            self.manger.tickets
            choice = int(input("Select the ticket number to edit:  "))
            new_price = float(input("Enter your new price '£' :"))

            self.manager.tickets[choice-1].price = new_price
            self.manager.sorting_inside_category()
            self.loader.save_csv(self.manager.tickets)

            print("price updated and saved successfully.")

        except(ValueError,IndexError):
            print("INVALID INPUT")

    