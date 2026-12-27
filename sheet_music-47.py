# === Stage 47: Постраничная навигация ===
# Project: SheetMusic
"""SheetMusic — page navigation abstraction, terminal-independent."""

from __future__ import annotations


class PageNavigator:
    """Navigate a flat list of items one page at a time.

    A page shows a fixed number of items.  This object never touches
    the terminal: it only reports the current position and the next
    page number to render, so any caller (CLI, test, GUI) can drive it.
    """

    def __init__(self, items, per_page=10):
        self.items = list(items)
        self.per_page = max(1, int(per_page))
        self.current = 0
        self.total_pages = self._total_pages()

    def _total_pages(self):
        count = len(self.items)
        if count == 0:
            return 1
        return (count + self.per_page - 1) // self.per_page

    def page_range(self):
        """Return the (start, stop) slice for the current page."""
        return (
            self.current * self.per_page,
            min((self.current + 1) * self.per_page, len(self.items)),
        )

    def current_page(self):
        start, stop = self.page_range()
        return self.items[start:stop]

    def go_next(self):
        if self.current < self.total_pages - 1:
            self.current += 1
            return True
        return False

    def go_previous(self):
        if self.current > 0:
            self.current -= 1
            return True
        return False

    def at_first(self):
        return self.current == 0

    def at_last(self):
        return self.current >= self.total_pages - 1

    def has_previous(self):
        return self.current > 0

    def has_next(self):
        return self.current < self.total_pages - 1

    def page_number(self):
        return self.current + 1

    def total(self):
        return self.total_pages

    def __repr__(self):
        return (
            f"PageNavigator(current={self.current + 1}, "
            f"total={self.total_pages}, per_page={self.per_page})"
        )
