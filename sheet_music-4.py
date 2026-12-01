# === Stage 4: Редактирование записей ===
# Project: SheetMusic
from typing import Dict, Optional


class NoteFieldError(ValueError):
    """Raised when an attempted edit targets a field that cannot be changed."""


ALLOWED_NOTE_FIELDS: Dict[str, str] = {
    "title": "Название",
    "composer": "Композитор",
    "arrangement": "Состав",
    "key": "Тональность",
}


def is_valid_note_key(key: str) -> bool:
    return key in ALLOWED_NOTE_FIELDS


def get_note_edit_fields() -> Dict[str, str]:
    return dict(ALLOWED_NOTE_FIELDS)


def apply_note_edit(
    note: Dict[str, str],
    changes: Dict[str, str],
) -> Dict[str, str]:
    """Return a new note dict with only allowed fields updated.

    The original dict is never mutated. Raises :class:`NoteFieldError`
    if a change targets a field outside of :data:`ALLOWED_NOTE_FIELDS`.
    """
    updated: Dict[str, str] = dict(note)
    for field, value in changes.items():
        if field not in ALLOWED_NOTE_FIELDS:
            raise NoteFieldError(
                f"Field {field!r} is not editable for a note "
                f"({field!r} is not in {sorted(ALLOWED_NOTE_FIELDS)})"
            )
        updated[field] = value
    return updated


def edit_note_by_id(
    notes: Dict[str, Dict[str, str]],
    note_id: str,
    changes: Dict[str, str],
) -> Optional[Dict[str, str]]:
    """Edit the note with the given id, returning the updated note.

    Returns ``None`` if no note with that id exists. Raises
    :class:`NoteFieldError` if any requested field is not editable.
    """
    if note_id not in notes:
        return None
    updated = apply_note_edit(notes[note_id], changes)
    notes[note_id] = updated
    return updated


def build_note_edit_form() -> str:
    lines = ["Ноты — редактирование:", ""]
    for field, label in ALLOWED_NOTE_FIELDS.items():
        lines.append(f"  {field} — {label}")
    lines.append("")
    lines.append("Допустимые поля для изменения:")
    for field in ALLOWED_NOTE_FIELDS:
        lines.append(f"  - {field}")
    lines.append("")
    lines.append("Недопустимые (только для чтения):")
    for field in ("id",):
        lines.append(f"  - {field}")
    return "\n".join(lines)
