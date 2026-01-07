#use case 3 
#accessing a csv file and returing ticket data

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
