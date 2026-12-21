# === Stage 36: Настройки приложения ===
# Project: SheetMusic
DEFAULT_SETTINGS = {
    "volume": 80,
    "tempo_unit": "bpm",
    "display": "full",
    "page_size": "A4",
}

VALID_TEMPO_UNITS = ("bpm", "beats", "quarter")
VALID_DISPLAY_MODES = ("full", "compact", "minimal")
VALID_PAGE_SIZES = ("A4", "A5", "Letter")


def validate_tempo_unit(value):
    if value not in VALID_TEMPO_UNITS:
        raise ValueError(f"Invalid tempo unit: {value!r}")
    return value


def validate_display_mode(value):
    if value not in VALID_DISPLAY_MODES:
        raise ValueError(f"Invalid display mode: {value!r}")
    return value


def validate_page_size(value):
    if value not in VALID_PAGE_SIZES:
        raise ValueError(f"Invalid page size: {value!r}")
    return value


def validate_volume(value):
    if not (0 <= value <= 100):
        raise ValueError(f"Volume must be between 0 and 100, got {value}")
    return value


def validate_settings(settings):
    if not isinstance(settings, dict):
        raise TypeError("Settings must be a dictionary")

    for key, value in settings.items():
        if key == "volume":
            validate_volume(value)
        elif key == "tempo_unit":
            validate_tempo_unit(value)
        elif key == "display":
            validate_display_mode(value)
        elif key == "page_size":
            validate_page_size(value)
        else:
            raise KeyError(f"Unknown setting: {key!r}")

    return settings


def build_settings(overrides=None):
    settings = dict(DEFAULT_SETTINGS)
    if overrides:
        validate_settings(overrides)
        settings.update(overrides)
    return settings


if __name__ == "__main__":
    print(build_settings({"volume": 50}))
