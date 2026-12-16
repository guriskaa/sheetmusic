# === Stage 28: Экспорт в CSV ===
# Project: SheetMusic
import csv
import io


def export_to_csv(records):
    """Serialize a list of note records to a CSV string.

    Each record is a dict with the keys: title, composer, ensemble, key.
    The returned value is a complete CSV document as a string, with proper
    quoting and escaping of fields that contain commas, quotes, or newlines.
    """
    fieldnames = ["title", "composer", "ensemble", "key"]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL, escapechar="\\")
    writer.writeheader()
    for record in records:
        writer.writerow({name: record.get(name, "") for name in fieldnames})
    return buffer.getvalue()


def parse_csv_string(csv_text):
    """Parse a CSV string produced by export_to_csv back into a list of records.

    The returned list contains dicts with the same keys used by the records,
    so the two functions form a round-trippable pair for note data.
    """
    reader = csv.DictReader(io.StringIO(csv_text))
    return [dict(row) for row in reader]
