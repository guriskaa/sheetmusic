# === Stage 14: Смена статуса ===
# Project: SheetMusic
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Status(str, Enum):
    ARCHIVED = "archived"
    PLAYING = "playing"
    MASTER = "master"
    RELEARNING = "relearning"
    DONE = "done"


# allowed transitions: source -> set of target statuses
_TRANSITIONS = {
    Status.ARCHIVED: {Status.RELEARNING},
    Status.PLAYING: {Status.RELEARNING, Status.MASTER, Status.DONE},
    Status.MASTER: {Status.RELEARNING, Status.DONE},
    Status.RELEARNING: {Status.PLAYING},
    Status.DONE: set(),
}


@dataclass
class Note:
    title: str
    composer: str
    ensemble: str
    key: str
    status: Status = Status.MASTER
    history: list = field(default_factory=list)


REASON_PLAYING = "started practicing"
REASON_MASTER = "perfected the piece"
REASON_DONE = "finished and mastered"
REASON_RELEARNING = "needs more work"
REASON_ARCHIVED = "temporarily set aside"


def change_status(note: Note, new_status: Status, reason: str) -> Optional[str]:
    if not isinstance(reason, str) or not reason.strip():
        return "reason must be a non-empty string"
    if new_status not in _TRANSITIONS.get(note.status, set()):
        return f"cannot move from {note.status.value} to {new_status.value}"
    note.status = new_status
    note.history.append((note.status.value, reason))
    return None
