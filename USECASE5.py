import csv
from datetime import datetime 


purchase_history = "purchase_history.csv"

class PurchaseHistory:

    def __init__(self,file_path = "purchase_history.csv"):
        self.file_path = file_path



    def saving_purchase(self, quantity , ticket):

        total_price = quantity*ticket

        with open(self.file_path , "a" , newline="" , encoding="utf-8")as file:
            writer = csv.writer(file)
            writer.row([ datetime.now(),
                        ticket.name ,
                        ticket.category, 
                        quantity,
                        ticket.price,
                        total_price])