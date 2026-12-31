# === Stage 52: Тесты импорта и экспорта ===
# Project: SheetMusic
import io
import csv
import json


def save_json(records, path):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(records, handle, ensure_ascii=False, indent=2)


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def save_csv(records, path):
    if not records:
        return
    fieldnames = ["id", "title", "composer", "ensemble", "key"]
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record)


def load_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def dumps_json(records):
    return json.dumps(records, ensure_ascii=False, indent=2)


def dumps_csv(records):
    if not records:
        return ""
    fieldnames = ["id", "title", "composer", "ensemble", "key"]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames)
    writer.writeheader()
    for record in records:
        writer.writerow(record)
    return buffer.getvalue()


def loads_csv(text):
    buffer = io.StringIO(text)
    return list(csv.DictReader(buffer))


def serialize(records):
    return dumps_csv(records)


def deserialize(text):
    return loads_csv(text)
