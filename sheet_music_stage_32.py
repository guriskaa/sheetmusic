# === Stage 32: Отчёт в Markdown ===
# Project: SheetMusic
import csv
import io
from collections import OrderedDict


def render_markdown_table(headers):
    """Return a Markdown table string for the given list of headers."""
    lines = []
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    return "\n".join(lines)


def report_to_markdown(rows):
    """Convert rows of strings into a Markdown table string.

    rows: list of tuples/lists, each a record with the same length.
    """
    headers = [str(value) for value in next(iter(rows), [])]
    table = render_markdown_table(headers)
    for record in rows:
        table += "\n" + "| " + " | ".join(str(value) for value in record) + " |"
    return table


def write_markdown_report(path, rows, title="Sheet Music Report"):
    """Write a Markdown report (table) to path and return the text."""
    content = f"# {title}\n\n"
    content += report_to_markdown(rows) + "\n"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    return content


def rows_to_csv(rows, path, delimiter=","):
    """Write rows to a CSV file using the standard csv module."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, delimiter=delimiter)
    if rows:
        writer.writerow([str(value) for value in next(iter(rows))])
    for record in rows:
        writer.writerow([str(value) for value in record])
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(buffer.getvalue())
    return path


def group_by_composer(rows, key_index):
    """Group report rows by the value found at key_index."""
    groups = OrderedDict()
    for record in rows:
        value = record[key_index]
        groups.setdefault(value, []).append(record)
    return groups


def build_works_report(works):
    """Build a Markdown report for the works library.

    works: iterable of dicts with keys title, composer, ensemble, key.
    """
    rows = [
        (
            work["title"],
            work["composer"],
            work["ensemble"],
            work["key"],
        )
        for work in works
    ]
    headers = ["Title", "Composer", "Ensemble", "Key"]
    return report_to_markdown([list(row) for row in rows], headers)
