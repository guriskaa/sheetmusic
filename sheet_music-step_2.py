# === Stage 2: Проверка полей ===
# Project: SheetMusic
from typing import Any, Dict, Optional


class FieldError(Exception):
    """Raised when a note field fails validation."""


def normalize_title(value: Any) -> str:
    """Return a cleaned, title-cased note title."""
    if not isinstance(value, str):
        raise FieldError("Title must be a string")
    cleaned = value.strip().lower()
    if not cleaned:
        raise FieldError("Title must not be empty")
    return cleaned.title()


def normalize_composer(value: Any) -> str:
    """Return a cleaned, title-cased composer name."""
    if not isinstance(value, str):
        raise FieldError("Composer must be a string")
    cleaned = value.strip().lower()
    if not cleaned:
        raise FieldError("Composer must not be empty")
    return cleaned.title()


def normalize_arrangement(value: Any) -> str:
    """Return a cleaned, title-cased arrangement name."""
    if not isinstance(value, str):
        raise FieldError("Arrangement must be a string")
    cleaned = value.strip().lower()
    if not cleaned:
        raise FieldError("Arrangement must not be empty")
    return cleaned.title()


def normalize_key(value: Any) -> str:
    """Return a cleaned, uppercase key signature."""
    if not isinstance(value, str):
        raise FieldError("Key must be a string")
    cleaned = value.strip().lower()
    if not cleaned:
        raise FieldError("Key must not be empty")
    return cleaned.upper()


def normalize_fields(note: Dict[str, Any]) -> Dict[str, str]:
    """Normalize every note field and store the result back into note."""
    normalized: Dict[str, str] = {}
    normalized["title"] = normalize_title(note.get("title"))
    normalized["composer"] = normalize_composer(note.get("composer"))
    normalized["arrangement"] = normalize_arrangement(note.get("arrangement"))
    normalized["key"] = normalize_key(note.get("key"))
    note.update(normalized)
    return normalized


def validate_note(note: Dict[str, Any]) -> None:
    """Validate all note fields, raising FieldError on the first problem."""
    try:
        normalize_fields(note)
    except FieldError as error:
        raise FieldError(f"Invalid note: {error}") from error


def parse_note(raw: Any) -> Dict[str, str]:
    """Parse and validate a raw note dict, returning a normalized copy."""
    if not isinstance(raw, dict):
        raise FieldError("Note must be a mapping")
    normalized = normalize_fields(dict(raw))
    validate_note(normalized)
    return normalized


if __name__ == "__main__":
    sample = {
        "title": "  symphony no. 5  ",
        "composer": "beethoven",
        "arrangement": "full orchestra",
        "key": "c minor",
    }
    result = parse_note(sample)
    print(result)
