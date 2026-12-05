# === Stage 9: Группировка ===
# Project: SheetMusic
from collections import defaultdict


def group_notes_by_composer(notes):
    grouped = defaultdict(list)
    for note in notes:
        grouped[note["composer"]].append(note)
    return grouped


def count_notes_by_composer(notes):
    grouped = group_notes_by_composer(notes)
    return {composer: len(items) for composer, items in sorted(grouped.items())}


def report_notes_by_composer(notes):
    counts = count_notes_by_composer(notes)
    total = sum(counts.values())
    for composer, count in counts.items():
        print(f"{composer}: {count}")
    print(f"Total: {total}")


if __name__ == "__main__":
    sample_notes = [
        {"title": "Clair de Lune", "composer": "Debussy", "formation": "Piano", "key": "F# minor"},
        {"title": "Moonlight Sonata", "composer": "Beethoven", "formation": "Piano", "key": "C# minor"},
        {"title": "Für Elise", "composer": "Beethoven", "formation": "Piano", "key": "E minor"},
        {"title": "Ave Maria", "composer": "Schubert", "formation": "Voice", "key": "C major"},
    ]
    report_notes_by_composer(sample_notes)
