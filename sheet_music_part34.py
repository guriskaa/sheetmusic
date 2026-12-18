# === Stage 34: Карточка записи ===
# Project: SheetMusic
def render_note_card(note, indent=0):
    pad = "  " * indent
    lines = [f"{pad}{note['title']}"]
    if note.get("composer"):
        lines.append(f"{pad}  Composer: {note['composer']}")
    if note.get("ensemble"):
        lines.append(f"{pad}  Ensemble: {note['ensemble']}")
    if note.get("key"):
        lines.append(f"{pad}  Key: {note['key']}")
    for perf in note.get("performances", []):
        lines.append(f"{pad}  - {perf['performer']} ({perf['year']})")
    return "\n".join(lines)


def render_note_cards(notes, indent=0):
    cards = [render_note_card(note, indent) for note in notes]
    return "\n".join(cards)
