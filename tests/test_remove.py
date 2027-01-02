import pytest
from remove import remove
from constants import fieldnames
import csv

@pytest.mark.parametrize("value, expected", [
    ("1", ["2", "3"]),
    ("3", ["1", "2"]),
    ("99", ["1", "2", "3"])
])
def test_remove(monkeypatch, tmp_path, value, expected):
    monkeypatch.setattr("builtins.input", lambda _: value)
    monkeypatch.chdir(tmp_path)
    rows = [
        {"id": 1, "date": "01/01/2027", "food": "Chicken", "calories": "300", "fat(g)": "2", "carbs(g)": "1", "protein(g)": "25", "sugar(g)": "0", "sodium(g)": "0"},
        {"id": 2, "date": "01/02/2027", "food": "Ice cream", "calories": "400", "fat(g)": "10", "carbs(g)": "8", "protein(g)": "3", "sugar(g)": "20", "sodium(g)": "100"},
        {"id": 3, "date": "01/02/2027", "food": "Popcorn", "calories": "150", "fat(g)": "8", "carbs(g)": "18", "protein(g)": "6", "sugar(g)": "5", "sodium(g)": "300"}
    ]
    with open("tracker.csv", "w") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    remove()

    with open("tracker.csv") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        


    assert [row["id"] for row in rows] == expected

    

