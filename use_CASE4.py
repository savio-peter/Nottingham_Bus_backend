#use case 4 
#displaying ticket for the user in a readable form.


def readable_ticket(ticket):            #makes the ticket into readable form
    ticket["price"]=int(ticket["topup_price_in_pence"])/100
    ticket["name"]= ticket["topup_title"]
    ticket["description"]= ticket["topup_description"]
    ticket["category"]= ticket["category_title"]
    ticket["passenger_class"]= ticket["topup_passenger_class_name"]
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
    print("pick your'e ticket category ")
    
    category_list = list(categories.key())                    #listing down the different-
    for i,category in enumerate(categories.key(), start=1): #categories and numbering it-
        print(f" {i}.   {category}")                        #for easy selection

    choice = int(input("Enter your category number:  "))
    return category_list[choice-1]

def displaying_ticket_bit(categories,selected_category):
    item = categories[selected_category]

    print(f"=======| {selected_category}|========")
    for i , ticket in enumerate(item , start = 1):
        print(f'{i}.  {ticket["name"]} - £{ticket["price"]}')
        print(ticket["description"])
        print(f'passenger class : {ticket["passenger_class"]}')








     
    


        