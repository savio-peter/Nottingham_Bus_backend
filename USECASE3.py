#use case 3
#reading and displaying ticket for the user in a readable form and saving the purschase details in a file.

import csv

FILE_PATH = "mobile_products_cleaned_v2.csv"

class LoadingTicket:
    def __init__(self,FILE_PATH):
        self.FILE_PATH=FILE_PATH


    def access_csv(self):
        try:
            with open(self.FILE_PATH, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                return [Ticket(row) for row in reader]
        
        except FileNotFoundError:
            print("ERROR: csv file not found.:") 
            return[]
        

    def save_csv(self,tickets):

        header = list(tickets[0].raw.keys())
        
        with open(self.FILE_PATH, 'w' , newline="", encoding="utf-8")as file:
            writer = csv.DictWriter(file, fieldnames = header)                #used www.geeksforgeeks.org for writing back
            writer.writeheader()
            for ticket in tickets:
                writer.writerow(ticket.to_dict())




class Ticket:
    def __init__(self,row : dict):                          #makes the ticket into readable form 

        self.raw = row                                      #keeping original data for later on
        
        self.price=int(row["topup_price_in_pence"])/100
        self.name= row["topup_title"]
        self.description= row["topup_description"]
        self.category= row["category_title"]
        self.passenger_class = row["topup_passenger_class_name"]
        self.duration = row["topup_entitlement_value"]
        self.ticket_type = row["topup_entitlement_type"]
        self.people_covered = row["topup_entitlement_quantity"]
        self.duration_unit=row["topup_entitlement_unit"]
        


    def to_dict(self):
        self.raw["topup_price_in_pence"] = int(self.price*100)   # this line helps to write back to dict when doing usecase 4 (admin mode)
        return self.raw



class ManagingTicket:
    def __init__(self,tickets):
        self.tickets = tickets
        self.categories = {}


    def grouping_category(self):                            # grouping by category
        for ticket in self.tickets:                         # looping through tickets      
            if ticket.category not in self.categories:
                self.categories[ticket.category] = []       # create an empty list for this category
            self.categories[ticket.category].append(ticket)


    def sorting_inside_category(self):
        for category in self.categories:                    #USED freecodecamp.org  TO FIGURE OUT SORTING
            self.categories[category] = sorted(self.categories[category] , key = lambda ticket: ticket.price)


class TicketOutput:
        def __init__(self,output):
            self.output = output


        def choose_category(self):

            
            print("========|  TICKET LIST |========")
            print("pick your ticket category ")
            try:
                category_list = list(self.output.categories.keys())                    #listing down the different-
                for i,category in enumerate(self.output.categories.keys(), start=1):   #categories and numbering it-
                    print(f" {i}.   {category}")                          #for easy selection

                choice = int(input("Enter your category number:  "))
                return category_list[choice-1]
            except:
                print("invlaid choice")


        def displaying_ticket_bit(self,category):
            tickets = self.output.categories[category]                        # menu system

            print(f"=======| {category}|========")
            for i , ticket in enumerate(tickets , start = 1):
                print(f' {i}. {ticket.name} -->   £{ticket.price}')
                print(f'      description                         : {ticket.description}')
                print(f'      passenger class                     : {ticket.passenger_class}')
                print(f'      duration ticket last once activated : {ticket.duration}{ticket.duration_unit}')
                print(f'      flexible/fixed                      : {ticket.ticket_type}')
                print(f'      Number of passengers                : {ticket.people_covered}')










     
    


        