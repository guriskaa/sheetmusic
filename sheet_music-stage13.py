# === Stage 13: Избранное ===
# Project: SheetMusic
from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class Note:
    title: str
    composer: str
    ensemble: str
    key: str
    is_favorite: bool = False
    favorites: List['Note'] = field(default_factory=list)


@dataclass
class Performance:
    note: Note
    date: str


class Favorites:
    def __init__(self) -> None:
        self._favorites: Set[Note] = set()

    def toggle_favorite(self, note: Note) -> None:
        if note in self._favorites:
            self._favorites.discard(note)
            note.is_favorite = False
        else:
            self._favorites.add(note)
            note.is_favorite = True

    def is_favorite(self, note: Note) -> bool:
        return note in self._favorites

    def add_favorite(self, note: Note) -> None:
        if note not in self._favorites:
            self._favorites.add(note)
            note.is_favorite = True

    def remove_favorite(self, note: Note) -> None:
        if note in self._favorites:
            self._favorites.discard(note)
            note.is_favorite = False

    def get_favorites(self) -> List[Note]:
        return sorted(
            self._favorites,
            key=lambda n: (n.title.lower(), n.composer.lower(), n.ensemble.lower()),
        )

    def count_favorites(self) -> int:
        return len(self._favorites)


def mark_favorite(note: Note, favorites: Favorites) -> None:
    favorites.add_favorite(note)


def unmark_favorite(note: Note, favorites: Favorites) -> None:
    favorites.remove_favorite(note)


def is_note_favorite(note: Note) -> bool:
    return note.is_favorite


def list_favorite_notes(favorites: Favorites) -> List[Note]:
    return favorites.get_favorites()


def count_favorite_notes(favorites: Favorites) -> int:
    return favorites.count_favorites()


def toggle_favorite_note(note: Note, favorites: Favorites) -> None:
    favorites.toggle_favorite(note)


def get_favorite_note_titles(favorites: Favorites) -> List[str]:
    return [note.title for note in favorites.get_favorites()]
