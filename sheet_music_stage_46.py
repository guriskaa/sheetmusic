# === Stage 46: Пошаговый ввод ===
# Project: SheetMusic
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable


@dataclass
class Note:
    title: str = ""
    composer: str = ""
    ensemble: str = ""
    key: str = ""


@dataclass
class Performance:
    note: Note = field(default_factory=Note)


def _blank() -> Note:
    return Note()


def _prompt(message: str) -> str:
    return input(message).strip()


def _validate(value: str, choices: list[str]) -> str:
    if not choices or value in choices:
        return value
    valid = ", ".join(choices)
    raise ValueError(f"Invalid value. Expected one of: {valid}")


def _select(message: str, choices: list[str]) -> str:
    while True:
        try:
            return _validate(_prompt(message), choices)
        except ValueError as exc:
            print(f"  {exc}")


def _ask_int(message: str, low: int, high: int) -> int:
    while True:
        raw = _prompt(message)
        try:
            value = int(raw)
        except ValueError:
            print(f"  Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Enter a number between {low} and {high}.")


def add_note(library: dict[str, Note],
            fields: Callable[[Note], None],
            on_success: Callable[[Note], None]) -> Note:
    existing_titles = {n.title.lower() for n in library.values() if n.title}

    def save(note: Note) -> None:
        on_success(note)

    while True:
        print("New note record")
        title = _validate(_prompt("Title: "), ["", *(existing_titles)])
        if not title:
            print("  Title cannot be empty.")
            continue
        composer = _select("Composer: ", ["", ""])
        ensemble = _select("Ensemble: ", ["", ""])
        key = _select("Key: ", ["", ""])
        note = Note(title=title, composer=composer,
                    ensemble=ensemble, key=key)
        if note.title.lower() in existing_titles:
            print(f"  '{note.title}' already exists.")
            continue
        break

    fields(note)
    save(note)
    print(f"  Saved: {note.title} ({note.composer}, {note.ensemble}, {note.key})")
    return note


if __name__ == "__main__":
    library: dict[str, Note] = {}

    def register(note: Note) -> None:
        library[note.title.lower()] = note

    add_note(library, _blank, register)
