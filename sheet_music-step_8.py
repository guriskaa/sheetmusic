# === Stage 8: Теги ===
# Project: SheetMusic
from dataclasses import dataclass, field
from typing import Dict, List, Iterable, Optional


@dataclass(frozen=True)
class Tag:
    name: str

    def __post_init__(self):
        object.__setattr__(self, "name", self.name.strip().lower())


@dataclass
class Note:
    title: str
    composer: str
    instrumentation: str
    key: str
    tags: List[Tag] = field(default_factory=list)

    def add_tag(self, tag: Tag) -> "Note":
        if tag.name not in self.tags:
            self.tags.append(tag)
        return self

    def remove_tag(self, tag: Tag) -> "Note":
        self.tags = [t for t in self.tags if t.name != tag.name]
        return self

    def has_tag(self, tag: Tag) -> bool:
        return any(t.name == tag.name for t in self.tags)

    def tags_of(self, tag: Tag) -> List[Tag]:
        return [t for t in self.tags if t.name == tag.name]

    def search_tags(self, pattern: str) -> List[Tag]:
        pattern = pattern.strip().lower()
        return [t for t in self.tags if pattern in t.name]


TAG_INDEX: Dict[str, List[Note]] = {}


def tag_index() -> Dict[str, List[Note]]:
    return TAG_INDEX


def index_note(note: Note) -> None:
    for tag in note.tags:
        TAG_INDEX.setdefault(tag.name, []).append(note)


def unindex_note(note: Note) -> None:
    for tag in list(note.tags):
        TAG_INDEX.get(tag.name, []).remove(note)
    note.tags.clear()


def search_by_tag(tag: Tag) -> List[Note]:
    return list(TAG_INDEX.get(tag.name, []))


def search_by_tag_pattern(pattern: str) -> List[Note]:
    pattern = pattern.strip().lower()
    result: List[Note] = []
    for tags in TAG_INDEX.values():
        for note in tags:
            for t in note.tags:
                if pattern in t.name and note not in result:
                    result.append(note)
                    break
    return result


def add_tag(note: Note, tag: Tag) -> None:
    note.add_tag(tag)
    index_note(note)


def remove_tag(note: Note, tag: Tag) -> None:
    if note.has_tag(tag):
        unindex_note(note)
    note.remove_tag(tag)


def clear_tag_index() -> None:
    TAG_INDEX.clear()
