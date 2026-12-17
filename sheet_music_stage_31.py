# === Stage 31: Миграции схемы ===
# Project: SheetMusic
import copy
from collections.abc import Callable


class MigrationError(Exception):
    """Raised when a schema migration cannot be applied."""


class SchemaMigrator:
    """Applies a chain of schema-migration functions to an evolving dataset.

    Each migration function receives the current dataset and returns a
    new dataset. Migrations are stored in a versioned chain so that the
    system can move forward or backward between known versions.
    """

    def __init__(self, migrations: dict[tuple[int, int], Callable[[dict], dict]]):
        self._chain = dict(sorted(migrations.items()))
        self._current = None

    @property
    def current_version(self) -> tuple[int, int]:
        if self._current is None:
            raise MigrationError("No migrations applied yet.")
        return self._current

    @property
    def available_versions(self) -> list[tuple[int, int]]:
        return list(self._chain.keys())

    def migrate_to(self, target: tuple[int, int], dataset: dict) -> dict:
        if target not in self._chain:
            raise MigrationError(f"Unknown target version: {target}")
        if self._current is None:
            self._current = (0, 0)
        return self._apply(self._current, target, dataset)

    def migrate_from(self, source: tuple[int, int], dataset: dict) -> dict:
        if source not in self._chain:
            raise MigrationError(f"Unknown source version: {source}")
        if self._current is None:
            self._current = (0, 0)
        return self._apply(self._current, source, dataset)

    def migrate(self, dataset: dict) -> dict:
        """Bring a dataset up to the latest known version."""
        if self._current is None:
            self._current = (0, 0)
        return self._apply(self._current, self._chain[-1], dataset)

    def _apply(self, start: tuple[int, int], target: tuple[int, int], dataset: dict) -> dict:
        if start == target:
            return copy.deepcopy(dataset)
        if start < target:
            step, reverse = target, False
        else:
            step, reverse = start, True
        current = copy.deepcopy(dataset)
        version = start
        while version != step:
            if (version, step) not in self._chain:
                raise MigrationError(f"No migration defined between {version} and {step}")
            current = self._chain[(version, step)](current)
            version = step
            if reverse:
                step -= 1
            else:
                step += 1
        self._current = step
        return current
