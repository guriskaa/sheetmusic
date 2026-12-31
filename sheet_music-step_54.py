# === Stage 54: Кэш отчётов ===
# Project: SheetMusic
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Callable, Hashable, TypeVar

T = TypeVar("T")

CACHE_DIR = Path(os.environ.get("SHEETMUSIC_CACHE_DIR", "cache"))
CACHE_DIR.mkdir(exist_ok=True)


def _cache_key(cache_dir: Path, report_name: str, inputs: tuple[Hashable, ...]) -> Path:
    digest = hashlib.sha256(
        "|".join(str(item) for item in inputs).encode("utf-8")
    ).hexdigest()
    return cache_dir / f"{report_name}_{digest}.json"


class ReportCache:
    """Invalidate cached report results when source data changes."""

    def __init__(self, cache_dir: Path | str | None = None) -> None:
        self.cache_dir = Path(cache_dir) if cache_dir else CACHE_DIR
        self.cache_dir.mkdir(exist_ok=True)

    def _key(self, report_name: str, inputs: tuple[Hashable, ...]) -> Path:
        digest = hashlib.sha256(
            "|".join(str(item) for item in inputs).encode("utf-8")
        ).hexdigest()
        return self.cache_dir / f"{report_name}_{digest}.json"

    def is_valid(self, report_name: str, inputs: tuple[Hashable, ...]) -> bool:
        cache_path = self._key(report_name, inputs)
        if not cache_path.exists():
            return False
        try:
            with cache_path.open("r", encoding="utf-8") as handle:
                payload = json.load(handle)
            return payload.get("inputs") == list(inputs)
        except (OSError, ValueError):
            return False

    def get(self, report_name: str, inputs: tuple[Hashable, ...]) -> list[T]:
        if not self.is_valid(report_name, inputs):
            self.invalidate(report_name, inputs)
        cache_path = self._key(report_name, inputs)
        with cache_path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
        return payload["result"]

    def set(self, report_name: str, inputs: tuple[Hashable, ...], result: list[T]) -> None:
        cache_path = self._key(report_name, inputs)
        payload = {"inputs": list(inputs), "result": result, "ts": time.time()}
        with cache_path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)

    def invalidate(self, report_name: str, inputs: tuple[Hashable, ...]) -> None:
        self._key(report_name, inputs).unlink(missing_ok=True)

    def invalidate_all(self) -> None:
        for item in self.cache_dir.glob("*.json"):
            item.unlink(missing_ok=True)


def cached_report(
    report_name: str,
    inputs: tuple[Hashable, ...],
    compute: Callable[[], list[T]],
    cache_dir: Path | str | None = None,
) -> list[T]:
    cache = ReportCache(cache_dir)
    if cache.is_valid(report_name, inputs):
        return cache.get(report_name, inputs)
    result = compute()
    cache.set(report_name, inputs, result)
    return result
