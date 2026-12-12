# === Stage 21: Ключевые метрики ===
# Project: SheetMusic
from collections import Counter
from typing import Iterable, TypeVar, Generic


T = TypeVar("T")


def key_metrics(collection: Iterable[T], *, total: int) -> dict:
    if total == 0:
        return {
            "total": 0,
            "unique": 0,
            "coverage": 0.0,
            "distribution": {},
            "average": 0.0,
        }

    counts = Counter(collection)
    unique = len(counts)
    distribution = dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))
    average = sum(counts.values()) / total

    return {
        "total": total,
        "unique": unique,
        "coverage": round(unique / total, 4),
        "distribution": distribution,
        "average": round(average, 4),
    }


def print_metrics(metrics: dict) -> None:
    print("=" * 40)
    print("SheetMusic Project Metrics")
    print("=" * 40)
    print(f"Total records : {metrics['total']}")
    print(f"Unique records: {metrics['unique']}")
    print(f"Coverage      : {metrics['coverage'] * 100:.2f}%")
    print(f"Average per item: {metrics['average']}")
    print("-" * 40)
    print("Distribution (by frequency):")
    for item, count in metrics["distribution"].items():
        bar = "#" * count
        print(f"  {item:<20} {count:<3} {bar}")
    print("=" * 40)


def summarize(collection: Iterable[T], *, total: int) -> None:
    metrics = key_metrics(collection, total=total)
    print_metrics(metrics)
