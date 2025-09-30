# helper.py
from __future__ import annotations
from dataclasses import dataclass
from typing import List
import datetime as dt

@dataclass
class Item:
    title: str
    date: dt.date
    isCompleted: bool = False

items: List[Item] = []

def get_all() -> List[Item]:
    return items

def bbbify(title: str) -> str:
    # falls ihr Teilaufgabe 1 (BBB-isierung) habt – sonst einfach title zurückgeben
    return title

def add(title: str, date_str: str) -> None:
    """
    Legt ein neues Item an. Erwartet date_str im Format YYYY-MM-DD.
    """
    title = (bbbify(title) or "").strip()
    if not title:
        return
    # Wichtig: in datetime.date umwandeln (pytest erwartet das)
    d = dt.datetime.strptime(date_str, "%Y-%m-%d").date()
    items.append(Item(title=title, date=d))

def toggle(index: int) -> None:
    items[index].isCompleted = not items[index].isCompleted

# helper.py
import io, csv
import datetime as _dt

def get_csv() -> str:
    """
    Liefert die Items als CSV-String mit Header:
    title,date,isCompleted
    Datum im ISO-Format (YYYY-MM-DD), Bool als "true"/"false".
    """
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["title", "date", "isCompleted"])
    for it in items:
        date_str = ""
        if isinstance(it.date, (_dt.date, _dt.datetime)):
            # bei datetime -> nur Datumsteil verwenden
            date_str = (it.date.date() if isinstance(it.date, _dt.datetime) else it.date).isoformat()
        writer.writerow([it.title, date_str, "true" if it.isCompleted else "false"])
    return buf.getvalue()
