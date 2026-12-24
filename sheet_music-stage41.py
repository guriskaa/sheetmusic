# === Stage 41: Разбор чисел и дат ===
# Project: SheetMusic
from datetime import date


class NumberParseError(ValueError):
    """Raised when a string cannot be parsed as an integer."""


class DateParseError(ValueError):
    """Raised when a string cannot be parsed as a date."""


def parse_int(text):
    """Parse a string as an int, returning None on empty input.

    Accepts optional surrounding whitespace and an optional leading sign.
    Raises NumberParseError for anything else.
    """
    if text is None:
        raise NumberParseError("cannot parse None as int")
    stripped = text.strip()
    if stripped == "":
        return None
    try:
        return int(stripped)
    except ValueError as exc:
        raise NumberParseError(f"invalid integer: {text!r}") from exc


def parse_date(text):
    """Parse a string as a date in YYYY-MM-DD format.

    Accepts optional surrounding whitespace. Raises DateParseError
    when the value is empty or not a valid date.
    """
    if text is None:
        raise DateParseError("cannot parse None as date")
    stripped = text.strip()
    if stripped == "":
        raise DateParseError("empty date")
    try:
        return date.fromisoformat(stripped)
    except ValueError as exc:
        raise DateParseError(f"invalid date: {text!r}") from exc


def parse_year(text):
    """Parse a string as a year, returning None when empty.

    Uses parse_int under the hood so it shares the same error handling.
    """
    return parse_int(text)


if __name__ == "__main__":
    print(parse_int("42"))
    print(parse_int("  -7 "))
    print(parse_int("  "))
    print(parse_date("1900-05-12"))
    print(parse_year("1812"))
