from constants import fieldnames
from log import log, get_number
from remove import remove
from ret import ret
from summary import summary
import csv
import os

print("Welcome to your Personal Nurtion Tracker!\n")

print("1. Log food")
print("2. Remove a food entry")
print("3. Return a food entry")
print("4. View a daily nutrion summary")

def main():
    with open("tracker.csv", "a") as file:
        csv_writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not os.path.getsize("tracker.csv"):
            csv_writer.writeheader()
    while True:
            try:
                user_option = get_number("Choose one of the options above: ")
                if user_option == 1:
                    log()
                    break
                elif user_option == 2:
                    remove()
                    break
                elif user_option == 3:
                    result = ret()
                    for key, value in result.items():
                        print(f'{key.capitalize()}: {value}')
                    break
                elif user_option == 4:
                    result = summary()
                    for key, value in result.items():
                        print(f'{key.capitalize()}: {value}')
                    break
                else:
                    raise ValueError
            except ValueError:
                print("Enter a number within range")
if "__main__" == __name__:
    main()

