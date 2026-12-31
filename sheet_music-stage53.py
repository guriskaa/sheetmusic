# === Stage 53: Проверки на случайных данных ===
# Project: SheetMusic
import random


def random_note():
    titles = [
        "Moonlight Sonata",
        "Für Elise",
        "Clair de Lune",
        "Gymnopédie No. 1",
        "The Blue Danube",
        "Rhapsody in Blue",
        "Canon in D",
        "Ave Maria",
        "Stars and Stripes Forever",
        "Für Alene",
    ]
    composers = [
        "Ludwig van Beethoven",
        "Franz Schubert",
        "Claude Debussy",
        "Erik Satie",
        "Johann Strauss II",
        "George Gershwin",
        "Johann Pachelbel",
        "Franz Schubert",
        "John Philip Sousa",
        "Ludwig van Beethoven",
    ]
    ensembles = [
        "Solo Piano",
        "String Quartet",
        "Full Orchestra",
        "Solo Piano",
        "Waltz Ensemble",
        "Jazz Big Band",
        "Baroque Ensemble",
        "Solo Voice with Piano",
        "Marching Band",
        "Solo Piano",
    ]
    keys = [
        "C major",
        "G minor",
        "E minor",
        "A minor",
        "F major",
        "D major",
        "B-flat major",
        "E-flat major",
        "C major",
        "G minor",
    ]
    return {
        "title": random.choice(titles),
        "composer": random.choice(composers),
        "ensemble": random.choice(ensembles),
        "key": random.choice(keys),
    }


def random_performances(note, count):
    return [
        {
            "note_title": note["title"],
            "composer": note["composer"],
            "ensemble": note["ensemble"],
            "key": note["key"],
            "performer": "Ensemble " + str(i),
            "date": "2024-01-0" + str((i % 9) + 1),
        }
        for i in range(count)
    ]


def random_dataset(seed):
    random.seed(seed)
    notes = []
    for _ in range(10):
        note = random_note()
        note["performances"] = random_performances(note, random.randint(1, 5))
        notes.append(note)
    return notes


def verify_dataset(notes):
    for note in notes:
        assert note["title"], "Title must not be empty"
        assert note["composer"], "Composer must not be empty"
        assert note["ensemble"], "Ensemble must not be empty"
        assert note["key"], "Key must not be empty"
        for performance in note["performances"]:
            assert performance["note_title"] == note["title"], "Performance note mismatch"
            assert performance["composer"] == note["composer"], "Performance composer mismatch"
            assert performance["ensemble"] == note["ensemble"], "Performance ensemble mismatch"
            assert performance["key"] == note["key"], "Performance key mismatch"
            assert performance["performer"], "Performer must not be empty"
            assert performance["date"], "Date must not be empty"


if __name__ == "__main__":
    dataset = random_dataset(42)
    verify_dataset(dataset)
    print("Random dataset generated and verified successfully")
