# === Stage 6: Связи между сущностями ===
# Project: SheetMusic
from collections import defaultdict


def load_performance_index(notes_path):
    """Build an index mapping each piece identifier to its performances."""
    pieces = defaultdict(list)
    with open(notes_path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [token.strip() for token in line.split("|")]
            if len(parts) < 4:
                continue
            title, composer, ensemble, key = parts[0], parts[1], parts[2], parts[3]
            identifier = normalize_identifier(title, composer, ensemble, key)
            pieces[identifier].append(parse_performance(parts))
    return pieces


def normalize_identifier(title, composer, ensemble, key):
    """Derive a stable lookup key from the piece's descriptive fields."""
    return "|".join(value.strip().lower() for value in (title, composer, ensemble, key))


def parse_performance(parts):
    """Convert a raw line into a simple performance record."""
    fields = [token.strip() for token in parts]
    return {
        "title": fields[0],
        "composer": fields[1],
        "ensemble": fields[2],
        "key": fields[3],
        "year": fields[4] if len(fields) > 4 else None,
    }


def get_performances_for_piece(pieces_index, query_title, query_composer, query_ensemble, query_key):
    """Return all performances matching the given piece description."""
    identifier = normalize_identifier(query_title, query_composer, query_ensemble, query_key)
    return list(pieces_index.get(identifier, []))


def check_integrity(pieces_index):
    """Verify that every indexed piece has at least one recorded performance."""
    empty = [identifier for identifier, performances in pieces_index.items() if not performances]
    return not empty


def write_report(pieces_index, output_path):
    """Persist a summary of pieces and their performance counts."""
    with open(output_path, "w", encoding="utf-8") as handle:
        for identifier, performances in sorted(pieces_index.items()):
            handle.write(f"{identifier}: {len(performances)}\n")


if __name__ == "__main__":
    pieces = load_performance_index("notes.csv")
    integrity_ok = check_integrity(pieces)
    print(f"Indexed {len(pieces)} pieces, integrity {'OK' if integrity_ok else 'FAILED'}")
    results = get_performances_for_piece(
        pieces, "Moonlight Sonata", "Beethoven", "Piano Solo", "C Minor"
    )
    print(f"Found {len(results)} performances for the requested piece")
    write_report(pieces, "performance_report.txt")
