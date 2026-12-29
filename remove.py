import csv
from constants import fieldnames
from log import get_number
def remove():
    n = get_number("Which food entry would you like to remove (ID): ")
    with open("tracker.csv") as file:
        reader = csv.DictReader(file)
        l = []
        found = False
        for row in reader:
            if int(row["id"]) == n:
                found = True
                continue
            else:

                l.append(row)

        if not found:
            print(f"{n} not a valid ID")
            return
        with open("tracker.csv", "w") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(l)
          
if __name__ == "__main__":
    remove()       


