# === Stage 3: Хранилище в памяти ===
# Project: SheetMusic
from typing import Dict, List, Optional


class Note:
    def __init__(self, note_id: str, title: str, composer: str, ensemble: str, key: str):
        self.id = note_id
        self.title = title
        self.composer = composer
        self.ensemble = ensemble
        self.key = key

    def __repr__(self):
        return f"Note(id={self.id!r}, title={self.title!r}, composer={self.composer!r}, ensemble={self.ensemble!r}, key={self.key!r})"


class NoteStore:
    def __init__(self):
        self._notes: Dict[str, Note] = {}

    def add(self, note_id: str, title: str, composer: str, ensemble: str, key: str) -> Note:
        note = Note(note_id, title, composer, ensemble, key)
        self._notes[note_id] = note
        return note

    def get(self, note_id: str) -> Optional[Note]:
        return self._notes.get(note_id)

    def list(self) -> List[Note]:
        return list(self._notes.values())

    def __len__(self):
        return len(self._notes)
