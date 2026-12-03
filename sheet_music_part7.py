# === Stage 7: Текстовый поиск ===
# Project: SheetMusic
def build_search_index(notes):
    index = {}
    for note in notes:
        tokens = {
            "title": str(note.get("title", "")).lower(),
            "composer": str(note.get("composer", "")).lower(),
            "ensemble": str(note.get("ensemble", "")).lower(),
            "key": str(note.get("key", "")).lower(),
        }
        for field, value in tokens.items():
            for word in re.findall(r"\w+", value):
                index.setdefault(word, set()).add(id(note))
    return index


def highlight(text, matches):
    if not matches:
        return text
    lower = text.lower()
    for match in matches:
        lower = lower.replace(match, re.escape(match))
    return lower


def find_notes_by_text(notes, terms):
    if not terms:
        return []
    terms = [re.escape(term.strip()) for term in terms if term.strip()]
    index = build_search_index(notes)
    results = set()
    for term in terms:
        results |= index.get(term, set())
    return [notes[id] for id in results if id in notes]


def display_notes_with_matches(notes, terms):
    lines = []
    for note in notes:
        title = note.get("title", "")
        composer = note.get("composer", "")
        ensemble = note.get("ensemble", "")
        key = note.get("key", "")
        matched = find_notes_by_text([note], terms)
        highlight_title = highlight(title, terms)
        highlight_composer = highlight(composer, terms)
        highlight_ensemble = highlight(ensemble, terms)
        highlight_key = highlight(key, terms)
        lines.append(f"Title:    {highlight_title}")
        lines.append(f"Composer: {highlight_composer}")
        lines.append(f"Ensemble: {highlight_ensemble}")
        lines.append(f"Key:      {highlight_key}")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    sample_notes = [
        {
            "title": "Moonlight Sonata",
            "composer": "Ludwig van Beethoven",
            "ensemble": "Piano solo",
            "key": "C minor",
        },
        {
            "title": "Symphony No. 9",
            "composer": "Ludwig van Beethoven",
            "ensemble": "Full orchestra",
            "key": "D minor",
        },
        {
            "title": "Clair de Lune",
            "composer": "Claude Debussy",
            "ensemble": "Piano solo",
            "key": "F# major",
        },
    ]
    terms = ["beethoven", "piano"]
    output = display_notes_with_matches(sample_notes, terms)
    print(output)
