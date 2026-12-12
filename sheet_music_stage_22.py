# === Stage 22: Активность по дням недели ===
# Project: SheetMusic
from collections import Counter
from typing import Dict, List


def build_activity_map(performance_log: List[str]) -> Dict[str, int]:
    """
    Build a text-based activity map by weekday from a list of performance
    identifiers. Each identifier is expected to be 'YYYY-MM-DD'. Performances
    that do not start with a valid date are skipped.
    """
    weekdays = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    counts: Dict[str, int] = {name: 0 for name in weekdays}
    parsed: Counter = Counter()

    for identifier in performance_log:
        try:
            parsed[identifier.split("-", 1)[0]] += 1
        except (IndexError, ValueError):
            continue

    for key, total in parsed.items():
        for weekday in weekdays:
            if key.endswith(weekday):
                counts[weekday] += total

    return counts


def render_activity_map(activity_map: Dict[str, int]) -> str:
    """
    Render the activity map as a simple text table with one row per weekday.
    """
    header = f"{'Weekday':<10}{'Count':>6}"
    lines = [header, "-" * len(header)]

    for weekday in activity_map:
        count = activity_map[weekday]
        bar = "#" * count
        lines.append(f"{weekday:<10}{count:>6} {bar}")

    return "\n".join(lines)


def print_activity_map(performance_log: List[str]) -> None:
    """
    Print the text-based activity map by weekday for the given performance log.
    """
    print(render_activity_map(build_activity_map(performance_log)))


if __name__ == "__main__":
    demo_log = [
        "2024-01-08",
        "2024-01-09",
        "2024-01-10",
        "2024-01-11",
        "2024-01-12",
        "2024-01-13",
        "2024-01-14",
        "2024-01-15",
        "2024-01-16",
        "2024-01-17",
        "not-a-date",
        "2024-01-18",
    ]
    print_activity_map(demo_log)
