import helper
import datetime


def test_add():
    # Given: I want to add a to-do with a date
    text = "Lorem ipsum"
    date = "2023-09-02"

    # When: I add the item
    helper.add(text, date)

    # Then: The most recently added to-do should have a date
    item = helper.items[-1]
    assert isinstance(item.date, datetime.date)


def test_get_csv_returns_valid_csv_string():
    data = [
        {"titel": "Traktandum 1", "beschreibung": "Test 1"},
        {"titel": "Traktandum 2", "beschreibung": "Test 2"},
    ]

    csv_string = helper.get_csv(data)

    assert isinstance(csv_string, str)
    assert "titel,beschreibung" in csv_string
    assert "Traktandum 1,Test 1" in csv_string
    assert "Traktandum 2,Test 2" in csv_string
