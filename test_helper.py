import helper
import datetime

def test_add():
    helper.items.clear()

    helper.add("Lorem ipsum", "2023-09-02")

    item = helper.items[-1]
    assert isinstance(item.date, datetime.date)
