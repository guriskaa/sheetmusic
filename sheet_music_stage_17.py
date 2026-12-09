# === Stage 17: Текстовая гистограмма ===
# Project: SheetMusic
def histogram_of_ensembles(performances):
    """Return a text histogram of the 'ensemble' field values.

    Each unique ensemble name is shown on its own line with a leading
    label and a block-bar made of '█' characters whose length is
    proportional to the number of performances using that ensemble.
    """
    counts = {}
    for performance in performances:
        ensemble = performance.get("ensemble")
        if ensemble:
            counts[ensemble] = counts.get(ensemble, 0) + 1

    if not counts:
        return ""

    max_count = max(counts.values())
    width = 40
    lines = []
    for ensemble in sorted(counts, key=lambda name: (-counts[name], name)):
        count = counts[ensemble]
        label = f"{ensemble:<20}"
        bar = "█" * (round(count / max_count * width))
        lines.append(f"{label} {bar} {count}")
    return "\n".join(lines)


def print_ensemble_histogram(performances):
    """Print the text histogram of ensemble values to stdout."""
    text = histogram_of_ensembles(performances)
    if text:
        print(text)
