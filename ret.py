import csv
from log import alpha
def ret():
    s = alpha("Food Name: ")
    with open("tracker.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["food"].lower() == s.lower():
                return {"Calories": int(row["calories"]), "Fat": int(row["fat(g)"]), "Carbs": int(row["carbs(g)"]), "Protein": int(row["protein(g)"])}
                
if __name__ == "__main__":
    print(ret())