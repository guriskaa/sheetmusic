# === Stage 12: Массовое обновление ===
# Project: SheetMusic
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

__all__ = ["DiffView", "apply_updates", "build_update_plan"]


@dataclass(frozen=True)
class DiffView:
    """Human-readable preview of the changes about to be applied.

    Each row describes a single note and reports the values that will
    change together with a flag indicating whether the note actually
    matches every condition.
    """

    title: str
    composer: str
    ensemble: str
    key: str
    matches: bool
    changes: tuple[str, ...] = field(default=())


def build_update_plan(
    notes: list[dict],
    conditions: dict[str, Callable[[dict], object]],
) -> list[DiffView]:
    """Create a preview of the update.

    ``conditions`` maps a field name to a predicate. A note is selected
    when every predicate returns a truthy value for that note. The
    returned list is ordered by title so the preview is easy to scan.
    """

    fields = tuple(conditions)
    rows: list[DiffView] = []

    for note in notes:
        changes = []
        for name, test in conditions.items():
            target = test(note)
            if target is None or target == note[name]:
                continue
            changes.append(f"{name}={note[name]!r}->{target!r}")

        selected = not changes
        rows.append(
            DiffView(
                title=note["title"],
                composer=note["composer"],
                ensemble=note["ensemble"],
                key=note["key"],
                matches=selected,
                changes=tuple(changes),
            )
        )

    rows.sort(key=lambda row: row.title.lower())
    return rows


def apply_updates(notes: list[dict], conditions: dict[str, Callable[[dict], object]]) -> list[str]:
    """Apply the plan described by ``conditions`` in place.

    Returns a list of confirmation messages, one per note that was
    actually modified. Notes that did not match every condition are
    skipped silently.
    """

    fields = tuple(conditions)
    messages: list[str] = []

    for note in notes:
        changes = []
        for name, test in conditions.items():
            target = test(note)
            if target is None or target == note[name]:
                continue
            note[name] = target
            changes.append(name)

        if changes:
            summary = ", ".join(f"{name}={note[name]!r}" for name in changes)
            messages.append(f'Updated "{note["title"]}": {summary}')

    return messages
