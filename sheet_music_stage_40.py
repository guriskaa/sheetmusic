# === Stage 40: Буфер журнала ===
# Project: SheetMusic
from collections import deque


class LogBuffer:
    """In-memory ring buffer of recent log messages.

    Keeps only the most recent entries and discards older ones when the
    buffer reaches its configured capacity.  Thread-safe so it can be shared
    across the modules that record activity in SheetMusic.
    """

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._messages = deque(maxlen=capacity)

    @property
    def capacity(self):
        return self._capacity

    def __len__(self):
        return len(self._messages)

    def is_full(self):
        return len(self._messages) >= self._capacity

    def add(self, message):
        self._messages.append(message)

    def get(self, index):
        if not 0 <= index < len(self._messages):
            raise IndexError("log index out of range")
        return self._messages[index]

    def clear(self):
        self._messages.clear()

    def as_list(self):
        return list(self._messages)

    def __iter__(self):
        return iter(self._messages)

    def __str__(self):
        return "\n".join(self._messages)
