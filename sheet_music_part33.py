# === Stage 33: Табличный вывод ===
# Project: SheetMusic
"""SheetMusic stage 33: console table rendering with aligned columns and truncation."""

from textwrap import fill

TRUNCATE_MARK = "…"

def _truncate(value: str, width: int) -> str:
    if width <= 0:
        return ""
    if len(value) <= width:
        return value
    return value[: width - len(TRUNCATE_MARK)].rstrip() + TRUNCATE_MARK

def _cell(value, width: int) -> str:
    text = str(value)
    if width <= 0:
        return ""
    text = _truncate(text, width)
    return text.ljust(width)

def _measure(values: list, widths: list) -> str:
    return "".join(_cell(value, width) for value, width in zip(values, widths))

def render_table(headers: list, rows: list, widths: list) -> str:
    lines = []
    lines.append(_measure(headers, widths))
    lines.append("─" * sum(widths))
    for row in rows:
        lines.append(_measure(row, widths))
    return "\n".join(lines)

def print_table(headers: list, rows: list, widths: list) -> None:
    print(render_table(headers, rows, widths))

def table_of_pieces(pieces: list) -> None:
    headers = ["Title", "Composer", "Ensemble", "Key"]
    widths = [30, 20, 18, 12]
    rows = [
        [p.title, p.composer, p.ensemble, p.key]
        for p in pieces
    ]
    print_table(headers, rows, widths)

def table_of_composers(composers: list) -> None:
    headers = ["Composer", "Pieces"]
    widths = [20, 30]
    rows = [
        [c.name, ", ".join(c.works)]
        for c in composers
    ]
    print_table(headers, rows, widths)

def table_of_ensembles(ensembles: list) -> None:
    headers = ["Ensemble", "Pieces"]
    widths = [20, 30]
    rows = [
        [e.name, ", ".join(e.works)]
        for e in ensembles
    ]
    print_table(headers, rows, widths)

def table_of_keys(keys: list) -> None:
    headers = ["Key", "Pieces"]
    widths = [12, 30]
    rows = [
        [k.name, ", ".join(k.works)]
        for k in keys
    ]
    print_table(headers, rows, widths)
