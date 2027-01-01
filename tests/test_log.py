from log import get_date, get_number, alpha, log
from constants import fieldnames
import csv
import pytest

@pytest.mark.parametrize("values, expected, optional", 
                         [(["-12", "100"], 100, False), 
                          (["cat", "200"], 200, False),
                          (["<<", "400"], 400, False), 
                         (["0"], 0, False),
                         ([""], "", True)])
def test_numbers(monkeypatch, values, expected, optional):
    inputs = iter(values)
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    
    assert get_number("Calories: ", optional=optional) == expected

@pytest.mark.parametrize("date, expected", [
    (["cat", "01/01/2027"], "01/01/2027"),
    (["1", "01/02/2027"], "01/02/2027"),
    (["01/3/2027", "01/03/2027"], "01/03/2027")
])
def test_date(monkeypatch, date, expected):
    inputs = iter(date)

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert get_date("Date(MM/DD/YYYY): ") == expected

@pytest.mark.parametrize("strings, expected", [
    (["1", "burger"], "burger"),
    (["", "ice cream"], "ice cream")
])
def test_alpha(monkeypatch, strings, expected):
    inputs = iter(strings)

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert alpha("Food: ") == expected

def test_log(monkeypatch, tmp_path):
    inputs = iter([
    "01/01/2027", "chicken", "300", "2", "1", "25", "0", "30"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.chdir(tmp_path)
    with open("tracker.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
    log()
    

    with open("tracker.csv") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 1
    assert rows[0]["id"] == "1"
    assert rows[0]["date"] == "01/01/2027"
    assert rows[0]["food"] == "chicken"
    assert rows[0]["calories"] == "300"
    assert rows[0]["fat(g)"] == "2"
    assert rows[0]["carbs(g)"] == "1"
    assert rows[0]["protein(g)"] == "25"
    assert rows[0]["sugar(g)"] == "0"
    assert rows[0]["sodium(g)"] == "30"