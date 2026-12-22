# === Stage 38: Настройки из окружения ===
# Project: SheetMusic
from os import environ


class EnvironmentError(Exception):
    pass


def _project_prefix():
    return "SHEETMUSIC_"


def _load_key(key):
    value = environ.get(_project_prefix() + key)
    if value is None or value == "":
        raise EnvironmentError(f"Missing environment variable {_project_prefix()}{key}")
    return value


def load_settings():
    return {
        "data_dir": _load_key("DATA_DIR"),
        "cache_dir": _load_key("CACHE_DIR"),
        "log_level": _load_key("LOG_LEVEL"),
        "default_key": _load_key("DEFAULT_KEY"),
        "max_workers": _load_key("MAX_WORKERS"),
    }


def get_bool(name, default):
    return environ.get(_project_prefix() + name, str(default)).lower() in {"1", "true", "yes", "on"}


def get_int(name, default):
    try:
        return int(environ.get(_project_prefix() + name, str(default)))
    except (TypeError, ValueError):
        raise EnvironmentError(f"Invalid integer for {_project_prefix()}{name}")
