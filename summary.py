import csv
from datetime import datetime, date
from log import get_date
def summary():
    calories = 0
    fat = 0
    carbs = 0
    protein = 0
    sodium = 0
    sugar = 0
    d = get_date("Date(MM/DD/YYYY): ")
    with open("tracker.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["date"] == d:
                calories += int(row["calories"])
                fat += int(row["fat(g)"])
                carbs += int(row["carbs(g)"])
                protein += int(row["protein(g)"])
                if row["sodium(g)"]:
                    sodium += int(row["sodium(g)"])
                if row["sugar(g)"]:
                    sugar += int(row["sugar(g)"])
                
        return f"Calories: {calories}\nFat: {fat}\nCarbs: {carbs}\nProtein: {protein}\nSodium: {sodium}\nSugar: {sugar}"


if "__main__" == __name__:
    print(summary())