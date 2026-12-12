# === Stage 23: Что требует внимания ===
# Project: SheetMusic
from __future__ import annotations


class RecordStatus:
    """States a record can be in.

    A record is *stuck* when it is neither finished, overdue, nor incomplete.
    """

    FINISHED = "finished"
    OVERDUE = "overdue"
    STUCK = "stuck"
    INCOMPLETE = "incomplete"
    NEEDS_ATTENTION = {OVERDUE, STUCK, INCOMPLETE}


class IncompleteFields:
    """Fields whose absence (or emptiness) makes a record incomplete."""

    __slots__ = ("title", "composer", "ensemble", "key")

    def __init__(self) -> None:
        self.title = "title"
        self.composer = "composer"
        self.ensemble = "ensemble"
        self.key = "key"


def is_overdue(record: dict, reference_date: str | None = None) -> bool:
    """Return True when a record is past its deadline.

    A record is overdue when it is finished and has a deadline, and the
    deadline is strictly before the reference date. The reference date may be
    omitted, in which case "today" is used via :func:`datetime.date.today`.
    """
    deadline = record.get("deadline")
    if not deadline:
        return False
    try:
        deadline_date = _parse_date(deadline)
    except ValueError:
        return False
    if reference_date is None:
        reference_date = datetime.date.today().isoformat()
    try:
        today = _parse_date(reference_date)
    except ValueError:
        return False
    return deadline_date < today


def is_stuck(record: dict) -> bool:
    """Return True when a finished record has no deadline at all."""
    return record.get("status") == RecordStatus.FINISHED and not record.get("deadline")


def is_incomplete(record: dict) -> None:  # placeholder, replaced below
    ...


def needs_attention(record: dict, reference_date: str | None = None) -> bool:
    """Return True when a record is overdue, stuck, or incomplete."""
    if is_overdue(record, reference_date):
        return True
    if is_stuck(record):
        return True
    if is_incomplete(record):
        return True
    return False


def _parse_date(value: str) -> datetime.date:
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y"):
        try:
            return datetime.datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unrecognized date format: {value!r}")


def summarize(records: list[dict], reference_date: str | None = None) -> dict[str, list[dict]]:
    """Split records into the three buckets that need attention.

    Returns a mapping with the keys ``overdue``, ``stuck`` and ``incomplete``,
    each holding the matching records. Records that are finished and on time
    are placed in ``finished`` so the caller can see what is healthy.
    """
    overdue: list[dict] = []
    stuck: list[dict] = []
    incomplete: list[dict] = []
    finished: list[dict] = []

    for record in records:
        if is_overdue(record, reference_date):
            overdue.append(record)
            continue
        if is_stuck(record):
            stuck.append(record)
            continue
        if is_incomplete(record):
            incomplete.append(record)
            continue
        finished.append(record)

    return {
        "overdue": overdue,
        "stuck": stuck,
        "incomplete": incomplete,
        "finished": finished,
    }


def is_incomplete(record: dict, required: IncompleteFields | None = None) -> bool:
    """Return True when a record is missing one of the required fields.

    The :class:`IncompleteFields` object lists which fields must be present and
    non-empty. By default every field of a sheet-music record is required.
    """
    fields = required if required is not None else IncompleteFields()
    for name in fields.__slots__:
        value = record.get(name)
        if value is None or (isinstance(value, str) and not value.strip()):
            return True
    return False


if __name__ == "__main__":
    sample = [
        {"title": "Overdue Song", "composer": "A", "ensemble": "X", "key": "C",
         "status": RecordStatus.FINISHED, "deadline": "2020-01-01"},
        {"title": "Stuck Song", "composer": "B", "ensemble": "Y", "key": "G",
         "status": RecordStatus.FINISHED},
        {"title": "", "composer": "C", "ensemble": "Z", "key": "D",
         "status": RecordStatus.FINISHED, "deadline": "2099-01-01"},
        {"title": "Healthy Song", "composer": "D", "ensemble": "W", "key": "A",
         "status": RecordStatus.FINISHED, "deadline": "2099-01-01"},
    ]
    report = summarize(sample)
    print("overdue:", len(report["overdue"]))
    print("stuck:", len(report["stuck"]))
    print("incomplete:", len(report["incomplete"]))
    print("finished:", len(report["finished"]))
