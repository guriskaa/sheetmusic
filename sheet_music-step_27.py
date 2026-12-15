# === Stage 27: Импорт из JSON ===
# Project: SheetMusic
import json


class RecordError(Exception):
    """Raised when a JSON record fails validation."""


def _validate(title):
    if not isinstance(title, str) or not title.strip():
        raise RecordError("missing or empty 'title'")
    return title.strip()


def _parse_record(raw):
    if not isinstance(raw, dict):
        raise RecordError("record is not an object")

    title = _validate(raw.get("title"))

    composer = raw.get("composer")
    if not isinstance(composer, str) or not composer.strip():
        raise RecordError("missing or empty 'composer'")
    composer = composer.strip()

    ensemble = raw.get("ensemble")
    if not isinstance(ensemble, str) or not ensemble.strip():
        raise RecordError("missing or empty 'ensemble'")
    ensemble = ensemble.strip()

    key = raw.get("key")
    if not isinstance(key, str) or not key.strip():
        raise RecordError("missing or empty 'key'")
    key = key.strip()

    return {"title": title, "composer": composer, "ensemble": ensemble, "key": key}


def import_from_json(json_string):
    """Parse a JSON string of records into a list of valid entries.

    Returns a tuple (accepted, rejected) where accepted holds the parsed
    records and rejected holds the original invalid raw entries.
    """
    accepted = []
    rejected = []
    parsed = json.loads(json_string)

    if isinstance(parsed, str):
        parsed = json.loads(parsed)
    if not isinstance(parsed, list):
        raise RecordError("top-level JSON must be a list of records")

    for raw in parsed:
        try:
            accepted.append(_parse_record(raw))
        except RecordError as exc:
            rejected.append({"raw": raw, "error": str(exc)})

    return accepted, rejected
