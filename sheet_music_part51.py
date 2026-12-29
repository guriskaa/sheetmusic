# === Stage 51: Тесты граничных случаев ===
# Project: SheetMusic
import datetime


def normalize_title(raw):
    if raw is None:
        return ""
    return raw.strip()


def normalize_composer(raw):
    if raw is None:
        return ""
    return raw.strip()


def normalize_ensemble(raw):
    if raw is None:
        return ""
    return raw.strip()


def normalize_key(raw):
    if raw is None:
        return ""
    return raw.strip().lower()


def parse_date(raw):
    if raw is None:
        return None
    raw = raw.strip()
    if not raw:
        return None
    formats = ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y/%m/%d", "%B %d, %Y", "%d %B %Y")
    for fmt in formats:
        try:
            return datetime.datetime.strptime(raw, fmt).date()
        except ValueError:
            continue
    return None


def parse_year(raw):
    if raw is None:
        return None
    raw = raw.strip()
    if not raw:
        return None
    try:
        year = int(raw)
    except ValueError:
        return None
    if not (0 <= year <= datetime.datetime.now().year):
        return None
    return year


def is_empty(raw):
    if raw is None:
        return True
    return raw.strip() == ""


def is_reasonably_long(raw, max_length=100000):
    if raw is None:
        return True
    return len(raw) <= max_length


def clamp_long_string(raw, limit=100000):
    if raw is None:
        return ""
    if len(raw) > limit:
        return raw[:limit]
    return raw


def build_record(title, composer, ensemble, key, date_raw, year_raw):
    record = {
        "title": normalize_title(title),
        "composer": normalize_composer(composer),
        "ensemble": normalize_ensemble(ensemble),
        "key": normalize_key(key),
        "date": parse_date(date_raw),
        "year": parse_year(year_raw),
    }
    if is_empty(record["title"]):
        record["title"] = "(untitled)"
    if is_empty(record["composer"]):
        record["composer"] = "(unknown)"
    if is_empty(record["ensemble"]):
        record["ensemble"] = "(unknown)"
    return record


def format_record(record):
    date_str = ""
    if record["date"] is not None:
        date_str = " " + record["date"].isoformat()
    return "{title} by {composer} for {ensemble} in {key}{date}".format(**record)


def validate_record(record):
    errors = []
    if not is_reasonably_long(record.get("title"), 100000):
        errors.append("title too long")
    if not is_reasonably_long(record.get("composer"), 100000):
        errors.append("composer too long")
    if not is_reasonably_long(record.get("ensemble"), 100000):
        errors.append("ensemble too long")
    if not is_reasonably_long(record.get("key"), 100000):
        errors.append("key too long")
    if record.get("year") is not None and record["year"] < 0:
        errors.append("year out of range")
    return errors


def main():
    test_cases = [
        ("", "  ", None, "", "1900-01-01", "1900"),
        ("A", "B", "String Quartet", "C major", "2021-05-04", "2021"),
        (None, None, None, None, None, None),
        ("Long Title", "Long Composer", "Long Ensemble", "Long Key", "9999-99-99", "9999"),
    ]
    for case in test_cases:
        record = build_record(*case)
        errors = validate_record(record)
        print(format_record(record))
        if errors:
            print("validation errors:", ", ".join(errors))
        else:
            print("record is valid")


if __name__ == "__main__":
    main()
