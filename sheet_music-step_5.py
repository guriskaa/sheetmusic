# === Stage 5: Связанная сущность ===
# Project: SheetMusic
"""SheetMusic.Execution: performance record linked to a work by id.

A performance (исполнение) references a work (ноты) through its id and
stores the date the work was performed. This module is self-contained
and relies only on the Python standard library.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional


@dataclass
class Work:
    """A musical work (ноты): title, composer, ensemble, and key."""

    work_id: str
    title: str
    composer: str
    ensemble: str
    key: str


@dataclass
class Performance:
    """A performance (исполнение) of a work recorded on a given date."""

    performance_id: str
    work_id: str
    date: date
    conductor: Optional[str] = None
    venue: Optional[str] = None


class MusicLibrary:
    """Holds works and performances and links them by work id."""

    def __init__(self) -> None:
        self._works: Dict[str, Work] = {}
        self._performances: List[Performance] = []

    def add_work(
        self,
        work_id: str,
        title: str,
        composer: str,
        ensemble: str,
        key: str,
    ) -> Work:
        if work_id in self._works:
            raise ValueError(f"Work '{work_id}' already exists")
        work = Work(work_id=work_id, title=title, composer=composer,
                    ensemble=ensemble, key=key)
        self._works[work_id] = work
        return work

    def add_performance(self, performance_id: str, work_id: str,
                        date: date,
                        conductor: Optional[str] = None,
                        venue: Optional[str] = None) -> Performance:
        if work_id not in self._works:
            raise KeyError(f"No work with id '{work_id}'")
        performance = Performance(performance_id=performance_id,
                                  work_id=work_id, date=date,
                                  conductor=conductor, venue=venue)
        self._performances.append(performance)
        return performance

    def get_performance(self, performance_id: str) -> Optional[Performance]:
        for performance in self._performances:
            if performance.performance_id == performance_id:
                return performance
        return None

    def performances_for_work(self, work_id: str) -> List[Performance]:
        return [
            performance for performance in self._performances
            if performance.work_id == work_id
        ]

    def list_works(self) -> List[Work]:
        return list(self._works.values())
