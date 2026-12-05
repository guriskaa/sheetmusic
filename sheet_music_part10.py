# === Stage 10: Постраничный вывод ===
# Project: SheetMusic
from typing import List, Dict, Any


def paginate(items: List[Any], page: int, page_size: int) -> Dict[str, Any]:
    """Return a single page of items with navigation metadata.

    page is 1-based. page_size must be a positive integer.
    """
    if page < 1:
        raise ValueError("page must be >= 1")
    if page_size < 1:
        raise ValueError("page_size must be >= 1")

    total = len(items)
    total_pages = (total + page_size - 1) // page_size if total else 0

    if total_pages == 0:
        return {
            "items": [],
            "page": page,
            "page_size": page_size,
            "total": 0,
            "total_pages": 0,
            "has_next": False,
            "has_prev": False,
        }

    start = (page - 1) * page_size
    end = start + page_size
    page_items = items[start:end]

    return {
        "items": page_items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1,
    }


def build_note_pages(notes: List[Dict[str, Any]], page: int, page_size: int) -> Dict[str, Any]:
    """Convenience wrapper paginating a list of note dictionaries."""
    return paginate(notes, page, page_size)
