# === Stage 45: Отмена и повтор ===
# Project: SheetMusic
from typing import Callable, Generic, TypeVar, List, Optional

T = TypeVar("T")


class OperationStack:
    """A stack of actions, each able to undo itself."""

    def __init__(self) -> None:
        self._undo_actions: List[Callable[[], None]] = []

    def push(self, undo_action: Callable[[], None]) -> None:
        self._undo_actions.append(undo_action)

    def pop(self) -> None:
        if self._undo_actions:
            self._undo_actions.pop()

    def undo(self) -> None:
        while self._undo_actions:
            self._undo_actions.pop()()

    def clear(self) -> None:
        self._undo_actions.clear()


class Command(Generic[T]):
    """A generic command pattern implementation."""

    def __init__(self, undo: Callable[[], None]) -> None:
        self._undo = undo

    def execute(self) -> None:
        self._undo()

    def undo(self) -> None:
        self._undo()


class UndoRedoStack:
    """Manages undo and redo stacks for operations."""

    def __init__(self) -> None:
        self._undo_stack: List[Callable[[], None]] = []
        self._redo_stack: List[Callable[[], None]] = []

    def push(self, undo_action: Callable[[], None]) -> None:
        self._undo_stack.append(undo_action)
        self._redo_stack.clear()

    def undo(self) -> None:
        if self._undo_stack:
            undo_action = self._undo_stack.pop()
            self._redo_stack.append(undo_action)
            undo_action()

    def redo(self) -> None:
        if self._redo_stack:
            redo_action = self._redo_stack.pop()
            self._undo_stack.append(redo_action)
            redo_action()

    def can_undo(self) -> bool:
        return bool(self._undo_stack)

    def can_redo(self) -> bool:
        return bool(self._redo_stack)

    def empty(self) -> None:
        self._undo_stack.clear()
        self._redo_stack.clear()
