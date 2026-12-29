# === Stage 49: Напоминания ===
# Project: SheetMusic
from datetime import date


def add_reminder(note, due: date) -> None:
    """Attach a due date to a note and record its reminder."""
    note["due"] = due


def is_overdue(note: dict, today: date | None = None) -> bool:
    """Return True when a note's reminder is past its due date."""
    if not note.get("due"):
        return False
    today = today or date.today()
    return note["due"] < today


def list_overdue_notes(notes: dict, today: date | None = None) -> list:
    """List the notes whose reminders are overdue, newest first."""
    today = today or date.today()
    overdue = [
        {"title": note["title"], "composer": note["composer"], "due": note["due"]}
        for note in notes.values()
        if is_overdue(note, today)
    ]
    overdue.sort(key=lambda item: item["due"], reverse=True)
    return overdue


def print_overdue_notes(notes: dict, today: date | None = None) -> None:
    """Print a short reminder report for all overdue notes."""
    overdue = list_overdue_notes(notes, today)
    if not overdue:
        print("No overdue reminders.")
        return
    print(f"{len(overdue)} overdue reminder(s):")
    for item in overdue:
        delta = item["due"] - date.today()
        remaining = abs(delta.days)
        suffix = "day" if remaining == 1 else "days"
        print(f"  - {item['title']} by {item['composer']} (due {item['due']}, {remaining} {suffix} ago)")


if __name__ == "__main__":
    library = {
        "1": {"title": "Sonata", "composer": "Doe", "ensemble": "Piano", "key": "C major", "due": date(2024, 1, 1)},
        "2": {"title": "Nocturne", "composer": "Roe", "ensemble": "Piano", "key": "G major"},
    }
    print_overdue_notes(library)
    add_reminder(library["2"], date(2024, 1, 5))
    print_overdue_notes(library)
    for item in list_overdue_notes(library):
        print(item)
