# === Stage 35: Цветной вывод ===
# Project: SheetMusic
import os
import sys


def _should_use_color():
    if os.environ.get("NO_COLOR") is not None:
        return False
    if os.environ.get("TERM") == "dumb":
        return False
    if not sys.stdout.isatty():
        return False
    return True


_USE_COLOR = _should_use_color()


def color(text, color_code):
    if _USE_COLOR:
        return f"\033[{color_code}m{text}\033[0m"
    return text


def colorize(text, color):
    return color(text, color)


RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
UNDERLINE = "\033[4m"
BLACK = 30
RED = 31
GREEN = 32
YELLOW = 33
BLUE = 34
MAGENTA = 35
CYAN = 36
WHITE = 37
BG_BLACK = 40
BG_RED = 41
BG_GREEN = 42
BG_YELLOW = 43
BG_BLUE = 44
BG_MAGENTA = 45
BG_CYAN = 46
BG_WHITE = 47


def title(text):
    return colorize(text, f"{BOLD}{CYAN}")


def subtitle(text):
    return colorize(text, f"{BOLD}{YELLOW}")


def entity_name(text):
    return colorize(text, f"{BOLD}{GREEN}")


def field_label(text):
    return colorize(text, f"{BOLD}{WHITE}")


def field_value(text):
    return colorize(text, f"{WHITE}{DIM}")


def header(text):
    return colorize(text, f"{BOLD}{CYAN}")


def divider(width=40):
    return colorize(" " + "-" * (width - 2) + " ", DIM)


def print_entity(entity):
    print(title(entity.get("name", "")))
    print()
    print(header("Composer:"))
    print("    " + field_value(entity.get("composer", "")))
    print()
    print(header("Ensemble:"))
    print("    " + field_value(entity.get("ensemble", "")))
    print()
    print(header("Key:"))
    print("    " + field_value(entity.get("key", "")))
    print()


def print_composer(composer):
    print(title(composer.get("name", "")))
    print()
    print(header("Works:"))
    for work in composer.get("works", []):
        print("    " + field_value(work.get("name", "")))
    print()


def print_ensemble(ensemble):
    print(title(ensemble.get("name", "")))
    print()
    print(header("Repertoire:"))
    for work in ensemble.get("works", []):
        print("    " + field_value(work.get("name", "")))
    print()


def print_tonality(key):
    print(title(key))
    print()
    print(header("Description:"))
    print("    " + field_value(key.get("description", "")))
    print()


def print_execution(execution):
    print(title(execution.get("title", "")))
    print()
    print(header("Performed by:"))
    print("    " + field_value(execution.get("ensemble", "")))
    print()
    print(header("Composer:"))
    print("    " + field_value(execution.get("composer", "")))
    print()
    print(header("Key:"))
    print("    " + field_value(execution.get("key", "")))
    print()
    print(header("Date:"))
    print("    " + field_value(execution.get("date", "")))
    print()
