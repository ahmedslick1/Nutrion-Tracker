import csv
from constants import fieldnames
from datetime import date, datetime
def log():


    with open("tracker.csv", "a") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        user_date = get_date("Date(MM/DD/YYYY): ")
        id = 0
        food = alpha("Food: ")
        calories = get_number("Calories: ")
        fat = get_number("Fat(g): ")
        carbs = get_number("Carbs(g): ")
        protein = get_number("Protein(g): ")
        sugar = get_number("Sugar(g): ", optional=True)
        sodium = get_number("Sodium(g): ", optional=True)
        with open("tracker.csv") as file:
            reader = csv.DictReader(file)
            l = [0]
            for row in reader:
                l.append(int(row["id"]))
            id = max(l) + 1
        writer.writerow({"id": id, "date": user_date, "food": food, "calories": calories, "fat(g)": fat, "carbs(g)": carbs, "protein(g)": protein, "sugar(g)": sugar, "sodium(g)": sodium})
        


def get_number(prompt, optional=False):
    
    while True:

        try:
            value = input(prompt)
            if optional == True and value.strip() == "":
                return ""
            if int(value) >= 0:
                return int(value)
            print("Enter positive number")
        except ValueError, TypeError:
            print("Enter a number")
            pass
def get_date(prompt):
    while True:
        try:
            return datetime.strptime(input(prompt) or 
                              date.today().strftime("%m/%d/%Y"), 
                              "%m/%d/%Y").strftime("%m/%d/%Y")
        except ValueError:
            print("Enter correct date format")
            pass
            
def alpha(prompt):
    while True:
        try:
            s = input(prompt)
            if any([char.isalpha() for char in s]):
                return s
            else:
                raise ValueError
        except ValueError:
            print("Enter Food")
            pass



if __name__ == "__main__":
    log()