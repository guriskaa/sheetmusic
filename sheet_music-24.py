# === Stage 24: Рекомендации ===
# Project: SheetMusic
from __future__ import annotations


def suggest_next_action(
    state: dict[str, object],
    *,
    known_composers: dict[str, int],
    known_arrangements: dict[str, int],
    known_keys: dict[str, int],
    known_pieces: dict[str, int],
) -> str:
    """Recommend the next meaningful step based on the current data state.

    Each keyword-only mapping counts how many rows reference a given value.
    The function returns a human-readable recommendation string.
    """
    if not state:
        return "Add the first piece (title, composer, arrangement, key)."

    pieces = state.get("pieces") or []
    executions = state.get("executions") or []

    if not pieces:
        return "Create the first Piece record before recording any execution."

    if not executions:
        return "Record the first execution (performance) of an existing piece."

    if not known_composers:
        return "Add composer reference data to enable lookups."
    if not known_arrangements:
        return "Add arrangement (ensemble) reference data to enable lookups."
    if not known_keys:
        return "Add key signature reference data to enable lookups."
    if not known_pieces:
        return "Add piece reference data so pieces can be resolved by id."

    orphan_executions = [
        e for e in executions if e.get("piece_id") not in known_pieces
    ]
    if orphan_executions:
        return (
            "Link execution(s) with missing piece_id to a known piece "
            "or create the missing piece record."
        )

    dominant_composer = max(
        known_composers.items(), key=lambda kv: kv[1], default=None
    )
    if pieces and dominant_composer:
        return (
            f"Enrich the corpus: add another piece by {dominant_composer[0]} "
            "to improve coverage, or broaden the composer set."
        )

    sparse_composers = len(known_composers) <= 1
    sparse_keys = len(known_keys) <= 1
    sparse_arrangements = len(known_arrangements) <= 1
    if sparse_composers and sparse_keys and sparse_arrangements:
        return (
            "Expand reference data: add more composers, keys, and "
            "arrangements to diversify the library."
        )

    multi = [
        name
        for name, count in known_composers.items()
        if count >= 2
    ]
    if multi:
        return (
            f"Recommended next action: add a new piece by one of the "
            f"active composers ({', '.join(multi)})."
        )

    return "Data looks complete; consider adding test cases for the library."
