#use case 3
#reading and displaying ticket for the user in a readable form.

import csv

FILE_PATH = "mobile_products_cleaned_v2.csv"

class LoadingTicket:
    def __init__(self,FILE_PATH):
        self.FILE_PATH=FILE_PATH


    def access_csv():
        try:
            with open(FILE_PATH, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                return [Ticket(row) for row in reader]
        
        except FileNotFoundError:
            print("ERROR: csv file not found.:") 
            return[]

class Ticket:
    def __init__(self,row : dict):         #makes the ticket into readable form 

        self.raw = row                     #keeping original data for later on
        
        self.price=int(row["topup_price_in_pence"])/100
        self.name= row["topup_title"]
        self.description= row["topup_description"]
        self.category= row["category_title"]
        self.passenger_class = row["topup_passenger_class_name"]
        self.duration = row["topup_entitlement_value"]
        self.ticket_type = row["topup_entitlement_type"]
        self.people_covered = row["topup_entitlement_quantity"]
        self.duration_unit=row["topup_entitlement_unit"]
        

def grouping_category(tickets):             # grouping by category
    categories = {}
    for ticket in tickets:                  # looping through tickets
        category = ticket["category"]       
        if category not in categories:
            categories[category] = []       # creating a new key for categories dict
        categories[category].append(ticket)
    return categories


def sorting_inside_category(categories):
    for category in categories:                #USED freecodecamp.org  TO FIGURE OUT SORTING
        categories[category] = sorted(categories[category] , key = lambda ticket: ticket["price"])
    return categories



def choose_category(categories):

    
    print("========|  TICKET LIST |========")
    print("pick your ticket category ")
    try:
        category_list = list(categories.keys())                    #listing down the different-
        for i,category in enumerate(categories.keys(), start=1):   #categories and numbering it-
            print(f" {i}.   {category}")                          #for easy selection

        choice = int(input("Enter your category number:  "))
        return category_list[choice-1]
    except:
        print("invlaid choice")


def displaying_ticket_bit(categories,selected_category):
    item = categories[selected_category]                               # menu system

    print(f"=======| {selected_category}|========")
    for i , ticket in enumerate(item , start = 1):
        print(f' {i}. {ticket["name"]} -->   £{ticket["price"]}')
        print(f'      description                         : {ticket["description"]}')
        print(f'      passenger class                     : {ticket["passenger_class"]}')
        print(f'      duration ticket last once activated : {ticket["duration"]}{ticket["duration_unit"]}')
        print(f'      flexible/fixed                      : {ticket["ticket_type"]}')
        print(f'      Number of passengers                : {ticket["topup_entitlement_quantity"]}')










     
    


        