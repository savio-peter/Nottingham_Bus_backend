
#User Registration

#use case2 
import random
import smtplib
from email.message import EmailMessage

class entry_credentials:

        def __init__(self):                                #initializing
                self.first_name = ""                       #creating instance of viariables
                self.last_name = ""
                self.email = ""
                self.code = ""
    

        def register(self):
            self.first_name = input("Enter first name: ")
            self.last_name = input("Enter the last name: ")
            self.email = input("Enter email ID: ")
            self.code = str(random.randint(100000,999999)) #Generating 6-digit pin 


        def sent_email(self):
            msg = EmailMessage()
            msg["Subject"]="Your Verification Code"
            msg["From"]="omg601977@gmail.com"
            msg["To"]=self.email
            msg.set_content(f"Hello {self.first_name}, your verification code : {self.code}")

            try:
                #Used docs.python.org to learn how to send email 
                server = smtplib.SMTP("smtp.gmail.com",587)               #creates a connection with the Gmail server
                server.starttls()                                         #Helps in data encryption with the help of TLS
                server.login("omg601977@gmail.com","bxvu nbwh rlwj qxle") #Its 16digit app password created from senders email
                server.send_message(msg)                                     #actually sends the email
                server.quit()                                             #Exit the server connection manually      
                print("Email sent succesfully!")
                response = str(input("Enter the ONE TIME PASSWORD : "))
            except:
                print("something went wrong")

            if self.code == response:
                print("you have logged in sucessfully")

            else:
                  print("ACCESS DENIED")
        