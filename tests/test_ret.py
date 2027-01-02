from ret import ret
import csv
import pytest
from constants import fieldnames

@pytest.mark.parametrize("value, expected", [
    ("chicken", {"Calories": 300, "Fat": 2, "Carbs": 1, "Protein": 25}),
    ("Ice cream", {"Calories": 400, "Fat": 10, "Carbs": 8, "Protein": 3})
])
def test_ret(monkeypatch, tmp_path, value, expected):
    rows = [{"id": 1, "date": "01/01/2027", "food": "Chicken", "calories": "300", "fat(g)": "2", "carbs(g)": "1", "protein(g)": "25", "sugar(g)": "0", "sodium(g)": "0"},
        {"id": 2, "date": "01/01/2027", "food": "Ice cream", "calories": "400", "fat(g)": "10", "carbs(g)": "8", "protein(g)": "3", "sugar(g)": "20", "sodium(g)": "100"},
        {"id": 3, "date": "01/02/2027", "food": "Popcorn", "calories": "150", "fat(g)": "8", "carbs(g)": "18", "protein(g)": "6", "sugar(g)": "5", "sodium(g)": "300"}]

    monkeypatch.setattr("builtins.input", lambda _: value)
    monkeypatch.chdir(tmp_path)
    with open("tracker.csv", "w") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    
    assert ret() == expected

    
    
    