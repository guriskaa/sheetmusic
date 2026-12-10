# === Stage 19: Сравнение периодов ===
# Project: SheetMusic
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class PeriodKey:
    """Sortable key for comparing two periods by key indicators.

    Attributes:
        name: period name (later periods sort first).
        start_year: first year of the period.
        end_year: last year of the period.
        dominant_composers: number of defining composers.
        dominant_genres: number of defining genres.
    """

    name: str
    start_year: int
    end_year: int
    dominant_composers: int
    dominant_genres: int


def compare_periods(left: PeriodKey, right: PeriodKey) -> str:
    """Compare two periods by key indicators.

    Ordering rule:
      1. earlier period (smaller start_year) sorts first.
      2. on tie, the period with the larger span (end_year - start_year) sorts first.
      3. on tie, the period with more dominant composers sorts first.
      4. on tie, the period with more dominant genres sorts first.
      5. on tie, the period with the alphabetically smaller name sorts first.

    Returns:
        'before' if left sorts before right,
        'after' if left sorts after right,
        'equal' if the periods are equivalent by all indicators.
    """

    span_left = right.end_year - left.start_year
    span_right = right.end_year - left.start_year
    if left.start_year != right.start_year:
        return 'before' if left.start_year < right.start_year else 'after'
    if span_left != span_right:
        return 'before' if span_left > span_right else 'after'
    if left.dominant_composers != right.dominant_composers:
        return 'before' if left.dominant_composers > right.dominant_composers else 'after'
    if left.dominant_genres != right.dominant_genres:
        return 'before' if left.dominant_genres > right.dominant_genres else 'after'
    if left.name != right.name:
        return 'before' if left.name < right.name else 'after'
    return 'equal'
