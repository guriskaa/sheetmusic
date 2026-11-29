# === Stage 1: Каркас модуля ===
# Project: SheetMusic
Note = tuple[str, str, str, str]


def make_demo_notes() -> list[Note]:
    notes = [
        ("Fur Elise", "Beethoven", "solo piano", "A minor"),
        ("Clair de Lune", "Debussy", "solo piano", "F sharp major"),
        ("Canon in D", "Pachelbel", "string quartet", "D major"),
        ("Ave Maria", "Schubert", "voice and piano", "C major"),
        ("Moonlight Sonata", "Beethoven", "solo piano", "C sharp minor"),
    ]
    return notes


def main() -> None:
    for title, composer, ensemble, key in make_demo_notes():
        print(f"{title:20} {composer:12} {ensemble:16} {key}")


if __name__ == "__main__":
    main()
