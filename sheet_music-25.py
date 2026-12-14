# === Stage 25: Сериализация ===
# Project: SheetMusic
import copy


def note_to_dict(note):
    return {
        "type": "note",
        "version": 1,
        "id": note.id,
        "name": note.name,
        "composer": note.composer,
        "arrangement": note.arrangement,
        "key": note.key,
    }


def note_from_dict(data):
    if not isinstance(data, dict):
        raise ValueError("note data must be a dict")
    if data.get("type") != "note":
        raise ValueError("unexpected note type")
    if data.get("version") != 1:
        raise ValueError("unsupported note version")
    return Note(
        id=data["id"],
        name=data["name"],
        composer=data["composer"],
        arrangement=data["arrangement"],
        key=data["key"],
    )


def performance_to_dict(performance):
    return {
        "type": "performance",
        "version": 1,
        "id": performance.id,
        "note_id": performance.note_id,
        "date": performance.date,
        "performer": performance.performer,
        "venue": performance.venue,
    }


def performance_from_dict(data):
    if not isinstance(data, dict):
        raise ValueError("performance data must be a dict")
    if data.get("type") != "performance":
        raise ValueError("unexpected performance type")
    if data.get("version") != 1:
        raise ValueError("unsupported performance version")
    return Performance(
        id=data["id"],
        note_id=data["note_id"],
        date=data["date"],
        performer=data["performer"],
        venue=data["venue"],
    )


def deep_copy_note(note):
    return note_from_dict(note_to_dict(note))


def deep_copy_performance(performance):
    return performance_from_dict(performance_to_dict(performance))


def notes_to_dicts(notes):
    return [note_to_dict(note) for note in notes]


def performances_to_dicts(performances):
    return [performance_to_dict(p) for p in performances]


def dicts_to_notes(note_dicts):
    return [note_from_dict(d) for d in note_dicts]


def dicts_to_performances(performance_dicts):
    return [performance_from_dict(d) for d in performance_dicts]


def validate_note_dict(data):
    if not isinstance(data, dict):
        return False
    if data.get("type") != "note":
        return False
    if data.get("version") != 1:
        return False
    if "id" not in data or "name" not in data:
        return False
    return True


def validate_performance_dict(data):
    if not isinstance(data, dict):
        return False
    if data.get("type") != "performance":
        return False
    if data.get("version") != 1:
        return False
    if "id" not in data or "note_id" not in data:
        return False
    return True


NOTE_VERSION = 1
PERFORMANCE_VERSION = 1


class SerializationError(Exception):
    pass


class VersionMismatch(SerializationError):
    pass


class TypeMismatch(SerializationError):
    pass
