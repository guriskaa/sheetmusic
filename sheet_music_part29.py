# === Stage 29: Загрузка из файла ===
# Project: SheetMusic
from pathlib import Path


class CorruptedState(Exception):
    pass


def load_state(path: str | os.PathLike) -> dict:
    path = Path(path)
    if not path.exists():
        return {}
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise CorruptedState(str(exc)) from exc
    state = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise CorruptedState(f"malformed line: {line!r}")
        key, value = line.split("=", 1)
        state[key.strip()] = value.strip()
    return state
