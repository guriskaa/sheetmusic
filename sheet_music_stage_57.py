# === Stage 57: Демонстрационный сценарий ===
# Project: SheetMusic
def demo():
    from sheetmusic import Note, Performance

    note = Note(
        title="Clair de Lune",
        composer="Claude Debussy",
        ensemble="solo piano",
        key="C minor",
    )

    performance = Performance(
        title=note.title,
        composer=note.composer,
        ensemble=note.ensemble,
        key=note.key,
        interpreter="Alexei Petrov",
        duration_minutes=9,
        year=1903,
    )

    print(performance)
    print(performance.interpreter)
    print(performance.duration_minutes, "minutes")
    print(performance.year)
    print(performance.key)
