# === Stage 15: Недельный отчёт ===
# Project: SheetMusic
from collections import Counter


def weekly_report(notes, performances):
    """Return a weekly textual report for notes and performances.

    notes: list of dicts with keys 'title', 'composer', 'formation', 'key'.
    performances: list of dicts with keys 'date', 'title', 'formation'.
    """
    lines = []
    lines.append("SheetMusic Weekly Report")
    lines.append("=" * 40)

    if not notes and not performances:
        lines.append("No data this week.")
        return "\n".join(lines)

    if notes:
        _render_notes_section(lines, notes)

    if performances:
        _render_performances_section(lines, performances)

    return "\n".join(lines)


def _render_notes_section(lines, notes):
    lines.append("")
    lines.append("Notes")
    lines.append("-" * 40)

    counts = Counter((n["title"], n["composer"]) for n in notes)
    lines.append(f"Total: {len(notes)} entries")

    lines.append("")
    lines.append("Title".ljust(24) + "Composer".ljust(20) + "Count")
    for (title, composer), count in counts.most_common():
        lines.append(title.ljust(24) + composer.ljust(20) + str(count))


def _render_performances_section(lines, performances):
    lines.append("")
    lines.append("Performances")
    lines.append("-" * 40)

    dates = [p["date"] for p in performances]
    date_counts = Counter(dates)
    busiest = date_counts.most_common(1)
    busiest_date = busiest[0][0] if busiest else "-"
    busiest_count = busiest[0][1] if busiest else 0

    lines.append(f"Total: {len(performances)} performances")
    lines.append(f"Busiest day: {busiest_date} ({busiest_count})")

    lines.append("")
    lines.append("Date".ljust(16) + "Formation".ljust(20) + "Title")
    for p in sorted(performances, key=lambda x: x["date"]):
        date = p["date"]
        formation = p["formation"]
        title = p["title"]
        lines.append(date.ljust(16) + formation.ljust(20) + title)


if __name__ == "__main__":
    sample_notes = [
        {"title": "Clair de Lune", "composer": "Debussy", "formation": "Solo", "key": "F#"},
        {"title": "Clair de Lune", "composer": "Debussy", "formation": "Ensemble", "key": "F#"},
        {"title": "Nocturne", "composer": "Chopin", "formation": "Solo", "key": "c"},
    ]
    sample_performances = [
        {"date": "2024-06-03", "title": "Clair de Lune", "formation": "Solo"},
        {"date": "2024-06-03", "title": "Nocturne", "formation": "Solo"},
        {"date": "2024-06-04", "title": "Clair de Lune", "formation": "Ensemble"},
    ]
    print(weekly_report(sample_notes, sample_performances))
