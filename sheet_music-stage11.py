# === Stage 11: Быстрые фильтры ===
# Project: SheetMusic
from datetime import datetime, timedelta


def _today() -> datetime:
    return datetime.now()


def filter_notes_by_due_date(notes, due_date):
    """Return notes whose due date is today, this week, or overdue.

    due_date is a datetime used as the reference point. Notes with no
    due date are treated as never-due and are excluded from all three
    filter results.
    """
    today = _today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    due_records = []
    for note in notes:
        due_date = getattr(note, "due_date", None)
        if due_date is None:
            continue
        record = {
            "title": note.title,
            "composer": note.composer,
            "ensemble": note.ensemble,
            "key": note.key,
            "due_date": due_date,
            "is_due_today": due_date == today,
            "is_due_this_week": week_start <= due_date <= week_end,
            "is_overdue": due_date < today,
        }
        due_records.append(record)

    return {
        "due_today": [r for r in due_records if r["is_due_today"]],
        "due_this_week": [r for r in due_records if r["is_due_this_week"]],
        "overdue": [r for r in due_records if r["is_overdue"]],
    }


def filter_due_dates(notes):
    """Convenience wrapper that filters notes by the current date."""
    return filter_notes_by_due_date(notes, _today())


class Note:
    def __init__(self, title, composer, ensemble, key):
        self.title = title
        self.composer = composer
        self.ensemble = ensemble
        self.key = key
        self.due_date = None


if __name__ == "__main__":
    today = datetime(2025, 1, 15)
    notes = [
        Note("Moonlight Sonata", "Beethoven", "Solo Piano", "C minor", today),
        Note("Canon in D", "Pachelbel", "Chamber", "D major", today),
        Note("Fugue", "Bach", "Solo Piano", "G minor", today + timedelta(days=3)),
        Note("Nocturne", "Chopin", "Solo Piano", "E minor", today - timedelta(days=1)),
    ]
    result = filter_notes_by_due_date(notes, today)
    for label in ("due_today", "due_this_week", "overdue"):
        print(label, result[label])
