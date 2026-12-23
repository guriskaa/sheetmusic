# === Stage 39: Журнал действий ===
# Project: SheetMusic
import logging
from typing import Optional

__all__ = ["configure_logger", "ActionEvent", "record_action"]

_LOG_NAME = "sheetmusic"
_DEFAULT_LEVEL = logging.INFO
_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def configure_logger(level: int = _DEFAULT_LEVEL,
                     fmt: Optional[str] = None,
                     date_fmt: Optional[str] = None) -> logging.Logger:
    """Create and configure the SheetMusic logger.

    Returns the configured logger. If a logger with the same name already
    exists, its level and format are updated in place and the same object
    is returned.
    """
    logger = logging.getLogger(_LOG_NAME)
    if fmt is None:
        fmt = _FORMAT
    if date_fmt is None:
        date_fmt = _DATE_FORMAT
    logger.setLevel(level)
    logger.handlers.clear()

    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(fmt=fmt, datefmt=date_fmt))
    logger.addHandler(handler)
    logger.propagate = False
    return logger


class ActionEvent:
    """Value object describing a single action performed against the library."""

    def __init__(self, action: str, entity: str, entity_id: str,
                 detail: Optional[str] = None):
        self.action = action
        self.entity = entity
        self.entity_id = entity_id
        self.detail = detail

    def message(self) -> str:
        base = f"{self.action} {self.entity}#{self.entity_id}"
        if self.detail:
            return f"{base} ({self.detail})"
        return base

    def __repr__(self) -> str:
        return (f"ActionEvent(action={self.action!r}, entity={self.entity!r}, "
                f"entity_id={self.entity_id!r}, detail={self.detail!r})")


def record_action(logger: logging.Logger,
                  action: str,
                  entity: str,
                  entity_id: str,
                  detail: Optional[str] = None) -> ActionEvent:
    """Log an action event at INFO level and return the event object."""
    event = ActionEvent(action=action,
                        entity=entity,
                        entity_id=entity_id,
                        detail=detail)
    logger.info(event.message())
    return event


def log_error(logger: logging.Logger,
              message: str,
              exc: Optional[BaseException] = None) -> None:
    """Log an error message, optionally with an attached exception."""
    logger.error(message, exc_info=exc)


def log_warning(logger: logging.Logger, message: str) -> None:
    logger.warning(message)


def log_debug(logger: logging.Logger, message: str) -> None:
    logger.debug(message)
