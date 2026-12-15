# === Stage 26: Экспорт в JSON ===
# Project: SheetMusic
import json


class Note:
    """A musical work with its author, ensemble, and key."""

    def __init__(self, title, composer, ensemble, key):
        self.title = title
        self.composer = composer
        self.ensemble = ensemble
        self.key = key

    def to_dict(self):
        return {
            "title": self.title,
            "composer": self.composer,
            "ensemble": self.ensemble,
            "key": self.key,
        }


class Performance:
    """A single performance of a note."""

    def __init__(self, note, performer, date):
        self.note = note
        self.performer = performer
        self.date = date

    def to_dict(self):
        return {
            "note": self.note.to_dict(),
            "performer": self.performer,
            "date": self.date,
        }


def build_catalog(notes, performances):
    """Build the catalog dictionary from notes and performances."""
    catalog = {
        "notes": notes,
        "performances": performances,
    }
    return catalog


def export_to_json(catalog, indent=4, sort_keys=True):
    """Export the catalog to a JSON string with indentation and sorted keys."""
    return json.dumps(catalog, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


if __name__ == "__main__":
    notes = [
        Note("Symphony No. 5", "Ludwig van Beethoven", "Full Orchestra", "c minor"),
        Note("Moonlight Sonata", "Ludwig van Beethoven", "Solo Piano", "c-sharp minor"),
        Note("Ave Maria", "Franz Schubert", "Voice and Piano", "g minor"),
    ]

    performances = [
        Performance(notes[0], "Berlin Philharmonic", "2019-05-12"),
        Performance(notes[1], "Maria Callas", "1955-08-20"),
        Performance(notes[2], "Vienna Symphony", "2020-01-15"),
    ]

    catalog = build_catalog(notes, performances)
    json_string = export_to_json(catalog)
    print(json_string)
