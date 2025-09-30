# test_csv.py
import io, csv
import helper
import datetime as dt

def test_get_csv_returns_valid_csv():
    # sauber starten
    helper.items.clear()

    # Testdaten ohne "b" im Titel (falls ihr eine BBB-"bbbify"-Funktion habt)
    helper.add("Alpha", "2023-09-02")
    helper.add("Meeting with Alice, Eve", "2023-09-03")

    data = helper.get_csv()              # <- zu implementieren
    reader = csv.DictReader(io.StringIO(data))
    rows = list(reader)

    # Header vorhanden und 2 Zeilen
    assert reader.fieldnames == ["title", "date", "isCompleted"]
    assert len(rows) == 2

    # Feldinhalte korrekt (CSV korrekt gequotet & Datum im ISO-Format)
    assert rows[0]["title"] == "Alpha"
    assert rows[0]["date"] == "2023-09-02"
    assert rows[0]["isCompleted"] == "false"

    assert rows[1]["title"] == "Meeting with Alice, Eve"  # enthält Komma -> muss gequotet werden
    assert rows[1]["date"] == "2023-09-03"
    assert rows[1]["isCompleted"] == "false"
