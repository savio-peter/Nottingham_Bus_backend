#USE CASE 1 
#ADMIN LOGin

from getpass import getpass
class AdminLogin:

    def __init__(self,username,password):
        self.username = username
        self.password = password


    def login(self):
        input_username = input("username")
        input_password = getpass("password") # this masks the password adding extra protection



        if input_username == "username" and input_password == "password":
            print("Welcome Admin")
            return True
        else:
            print("Wrong credentials")
            return False
    

