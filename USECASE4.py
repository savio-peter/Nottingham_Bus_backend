#making a class so that admin can edit the price and store it

class AdminMode():
    

    def __init__(self,manager,loader):
        self.manager = manager
        self.loader = loader

    
    def ChooseCategory(self):

        print("========| ADMIN : select the category |=======")

        categories = list(self.manager.categories.keys())

        for i , category in enumerate(categories , start=1):
            print(f"{i}.   {category} ")

        try:
            pick = int(input("Select you category index : "))
            return categories[pick-1]
        
        except(ValueError,IndexError):
            print("INVALID INPUT")
            return None


    def PickTicket(self,category):
        print(f"===== SELECT THE TICKET =====")

        tickets = self.manager.categories[category]

        for i , ticket in enumerate(tickets, start =1 ):
            print(f"{i}.  {ticket.name} ---> {ticket.price}")

        try: 
            pick = int(input("Select ticket to edit : "))
            return tickets[pick-1]
        
        except(ValueError,IndexError):
            print("INVALID INPUT")
            return None
    def EditTicket(self):
        
        category = self.ChooseCategory()  # selected category
        if not category:
            return 
        
        ticket = self.PickTicket(category) # selected price
        if not ticket:
            return

        print(f" Selected Ticket for editing: {ticket.name}")
        print(f"Current price : {ticket.price}")

        try:
            new_price = float(input("Enter your new price '£' :"))
            ticket.price = new_price

            
            self.manager.sorting_inside_category()
            self.loader.save_csv(self.manager.tickets)

            print("price updated and saved successfully.")

        except ValueError:
            print("INVALID INPUT")

    