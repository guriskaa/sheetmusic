# === Stage 37: Транспонирование ===
# Project: SheetMusic
"""Key transposition utilities for the SheetMusic notation library.

Provides shifting of tonalities by a given number of semitones, along with
helper definitions for note names and the major/minor key signatures.
"""

# Chromatic note names in ascending pitch order.
NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")

# Number of sharps (or flats) in the major scale for each semitone offset.
_MAJOR_SHARPS = (0, 1, 3, 4, 5, 6, 8, 9, 11, 12, 14, 16)
_MAJOR_FLATS = (0, 8, 7, 6, 5, 4, 3, 2, 1, 0, -1, -2, -3)

# Number of sharps (or flats) in the minor scale for each semitone offset.
_MINOR_SHARPS = (0, 8, 7, 6, 5, 4, 3, 2, 1, 0, -1, -2, -3)
_MINOR_FLATS = (0, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8)

# Map a flat count to its corresponding flat name.
_FLAT_NAME = {
    0: "",
    1: "B",
    2: "E",
    3: "A",
    4: "D",
    5: "G",
    6: "C",
    7: "F",
    8: "B",
    -1: "F",
    -2: "C",
    -3: "G",
    -4: "D",
    -5: "A",
    -6: "E",
    -7: "B",
}


def normalize_note(note):
    """Return the canonical note name for a possibly mixed-case input."""
    return note.upper()


def shift_note(note, semitones):
    """Return the note name after moving ``semitones`` semitones up or down."""
    index = NOTE_NAMES.index(normalize_note(note))
    return NOTE_NAMES[(index + semitones) % 12]


def major_key_signature(semitones):
    """Return ``(root_note, flat_count)`` for a major key ``semitones`` up.

    ``flat_count`` is negative for flat keys and positive for sharp keys.
    """
    root = shift_note("C", semitones)
    sharps = _MAJOR_SHARPS[(semitones % 12 + 12) % 12]
    flat_count = -sharps
    if flat_count < 0:
        flat_count = _MAJOR_FLATS[(semitones % 12 + 12) % 12]
    return root, flat_count


def minor_key_signature(semitones):
    """Return ``(root_note, flat_count)`` for a natural minor key ``semitones`` up.

    The natural minor key shares its signature with the relative major, which
    sits a minor third (three semitones) above the minor root.
    """
    root = shift_note("C", semitones + 3)
    sharps = _MAJOR_SHARPS[(semitones % 12 + 12) % 12]
    flat_count = -sharps
    if flat_count < 0:
        flat_count = _MAJOR_FLATS[(semitones % 12 + 12) % 12]
    return root, flat_count


def format_major_key(semitones):
    """Return a human-readable major key name for the given semitone offset."""
    root, flat_count = major_key_signature(semitones)
    if flat_count == 0:
        return root
    if flat_count > 0:
        return f"{root}#{flat_count}"
    flat_name = _FLAT_NAME[flat_count]
    return f"{flat_name}{flat_count}"


def format_minor_key(semitones):
    """Return a human-readable minor key name for the given semitone offset."""
    root, flat_count = minor_key_signature(semitones)
    if flat_count == 0:
        return root
    if flat_count > 0:
        return f"{root}#{flat_count}"
    flat_name = _FLAT_NAME[flat_count]
    return f"{flat_name}{flat_count}"
