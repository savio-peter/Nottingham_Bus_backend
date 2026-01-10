#use case2 
import random
import smtplib
class entry_credentials:

        def __init__(self):
                self.first_name = ""
                self.last_name = ""
                self.email = ""
                self.code = ""
    

        def register(self):
            self.first_name = input("Enter first name: ")
            self.last_name = input("Enter the last name: ")
            self.email = input("Enter email ID: ")

