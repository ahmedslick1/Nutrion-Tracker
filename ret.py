import csv
from log import alpha
def ret():
    s = alpha("Food Name: ")
    with open("tracker.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["food"].lower() == s.lower():
                return f"Calories: {row["calories"]}\nFat: {row["fat(g)"]}g\nCarbs: {row["carbs(g)"]}g\nProtein: {row["protein(g)"]}g"
                
if __name__ == "__main__":
    print(ret())