#use case 3
#reading and displaying ticket for the user in a readable form.

import csv

FILE_PATH = "mobile_products_cleaned_v2.csv"

def access_csv():
    try:
        with open(FILE_PATH, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    
    except FileNotFoundError:
        print("ERROR: csv file not found.:") 
        return[]

def readable_ticket(ticket):            #makes the ticket into readable form
    ticket["price"]=int(ticket["topup_price_in_pence"])/100
    ticket["name"]= ticket["topup_title"]
    ticket["description"]= ticket["topup_description"]
    ticket["category"]= ticket["category_title"]
    ticket["passenger_class"]= ticket["topup_passenger_class_name"]
    ticket["duration"] = (ticket["topup_entitlement_value"])
    ticket["ticket_type"]= ticket["topup_entitlement_type"]
    ticket["people_covered"]= (ticket["topup_entitlement_quantity"])
    ticket["duration_unit"]=ticket["topup_entitlement_unit"]
    return ticket 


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
    item = categories[selected_category]

    print(f"=======| {selected_category}|========")
    for i , ticket in enumerate(item , start = 1):
        print(f' {i}. {ticket["name"]} -->   £{ticket["price"]}')
        print(f'      description                         : {ticket["description"]}')
        print(f'      passenger class                     : {ticket["passenger_class"]}')
        print(f'      duration ticket last once activated : {ticket["duration"]}{ticket["duration_unit"]}')
        print(f'      flexible/fixed                      : {ticket["ticket_type"]}')
        print(f'      Number of passengers                : {ticket["topup_entitlement_quantity"]}')



if __name__ =="__main__":
    tickets = access_csv()
    tickets = [readable_ticket(ticket) for ticket in tickets]

    categories = grouping_category(tickets)
    categories = sorting_inside_category(categories)

    selected_category = choose_category(categories)

    displaying_ticket_bit(categories , selected_category)








     
    


        