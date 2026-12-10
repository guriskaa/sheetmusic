# === Stage 18: Прогноз сроков ===
# Project: SheetMusic
from datetime import date, timedelta


class Interval:
    """A single gap between two consecutive performances of a piece."""

    def __init__(self, start: date, end: date):
        self.start = start
        self.end = end

    @property
    def days(self) -> int:
        return (self.end - self.start).days

    def __repr__(self) -> str:
        return f"Interval({self.start}, {self.end})"


def forecast_next(interval_history) -> date | None:
    """Estimate the next performance date from a sequence of intervals.

    Accepts either a list of Interval objects or a list of date pairs.
    Returns the projected date, or None when the history is empty or
    contains no usable, positive-length intervals.
    """
    if not interval_history:
        return None

    lengths = []
    for item in interval_history:
        if isinstance(item, Interval):
            length = item.days
        else:
            start, end = item
            length = (end - start).days
        if length > 0:
            lengths.append(length)

    if not lengths:
        return None

    if len(lengths) == 1:
        return lengths[0]

    return int(round(sum(lengths) / len(lengths))) + timedelta(days=0)


def forecast_next_after(last: date, interval_history) -> date | None:
    """Project the next performance date relative to a known last date.

    The interval history may be absolute Interval objects or date pairs.
    Returns the projected date, or None when there is nothing to forecast.
    """
    projected = forecast_next(interval_history)
    if projected is None:
        return None
    return last + projected
