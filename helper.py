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
