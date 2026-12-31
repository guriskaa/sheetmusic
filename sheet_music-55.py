# === Stage 55: Обработка ошибок верхнего уровня ===
# Project: SheetMusic
def run_library():
    """Top-level entry point with graceful error handling."""
    exit_code = 0
    try:
        try:
            catalog = load_catalog()
            perform(catalog)
        except FileNotFoundError as exc:
            print(f"Error: data file not found — {exc.filename}")
            exit_code = 1
        except ValueError as exc:
            print(f"Error: invalid data — {exc}")
            exit_code = 2
        except IOError as exc:
            print(f"Error: unable to read data — {exc}")
            exit_code = 3
        except Exception as exc:  # noqa: BLE001
            print(f"Unexpected error: {exc}")
            exit_code = 9
    finally:
        sys.exit(exit_code)


def load_catalog(path="notes.dat"):
    """Read a simple catalog file of notes."""
    notes = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            title = parts[0]
            composer = parts[1] if len(parts) > 1 else "Unknown"
            ensemble = parts[2] if len(parts) > 2 else "Unknown"
            key = parts[3] if len(parts) > 3 else "Unknown"
            notes.append((title, composer, ensemble, key))
    return notes


def perform(notes):
    """Print the catalog with a friendly header."""
    print("SheetMusic Library:")
    print("-" * 40)
    if not notes:
        print("No works available.")
        return
    for index, (title, composer, ensemble, key) in enumerate(notes, start=1):
        print(f"{index}. {title}")
        print(f"   Composer: {composer}")
        print(f"   Ensemble: {ensemble}")
        print(f"   Key: {key}")
        print("-" * 40)


if __name__ == "__main__":
    run_library()
