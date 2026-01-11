import csv
from datetime import datetime 


purchase_history = "purchase_history.csv"

class PurchaseHistory:

    def __init__(self,file_path = "purchase_history.csv"):
        self.file_path = file_path



    def saving_purchase(self,ticket,quantity):

        total_price = quantity*ticket.price

        with open(self.file_path , "a" , newline="" , encoding="utf-8")as file:
                                                      
            writer = csv.writer(file)
            writer.writerow([ datetime.now(),          #saves history in the purchase_history.csv
                        ticket.name ,
                        ticket.category, 
                        quantity,
                        ticket.price,
                        total_price])
            


class Checkout:

    def __init__(self, manager,output,history):
        self.output = output
        self.manager = manager
        self.history = history

    def buy_ticket(self):

        basket =[]            #stores ticket
        while True:
            category = self.output.choose_category()

            if not category:
                return
            
            tickets = self.manager.categories[category]     
            for i, ticket in enumerate(tickets , start =1):
                print(f"{i}.{ticket.name} - £{ticket.price}")
                
            try:
                choice = int(input("Select your ticket"))
                ticket = tickets[choice-1]

                quantity = int(input("Enter quantity please : "))

                if quantity <=0:
                    print("quantity must be atleast 1 ")
                    continue
                
                basket.append((ticket,quantity))



                response = input("Do you want to purchase more ticket (y/n)")
                if response.lower() != "y":
                    break

            except(ValueError,IndexError):
                  print("Invaild Input")
                

        if not basket:
            print("no ticket purchased")
            return
            
        print("===== CHECKOUT SUMMARY =====")

        total_cost=0
        for ticket,quantity in basket:
            cost = ticket.price*quantity
            total_cost += cost
            self.history.saving_purchase(ticket,quantity)  # saves each line in the summary        
           
            print(f"{ticket.name} ---{ticket.price}*{quantity} -- £{cost}")

        print("**************************************")
        print("YOUR PURCHASE IS SUCCESSFULLY COMPLETED")
        print(f"Total amount £{total_cost}")


           