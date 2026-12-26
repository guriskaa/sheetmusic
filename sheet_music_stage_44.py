# === Stage 44: Алиасы команд ===
# Project: SheetMusic
"""SheetMusic: command aliases and user abbreviations."""

import re
from typing import Dict, List, Tuple


class AliasRegistry:
    """Maps user-friendly tokens to canonical sheet-music entities."""

    def __init__(self) -> None:
        self._commands: Dict[str, str] = {}
        self._aliases: Dict[str, str] = {}
        self._abbreviations: Dict[str, str] = {}

    def register_command(self, alias: str, target: str) -> None:
        """Register a command alias, e.g. 'ls' -> 'list_sheets'."""
        if not alias or not target:
            raise ValueError("alias and target must be non-empty strings")
        self._commands[alias.strip().lower()] = target.strip()

    def register_alias(self, short: str, long: str) -> None:
        """Register an alias for a canonical entity name."""
        if not short or not long:
            raise ValueError("short and long must be non-empty strings")
        self._aliases[short.strip().lower()] = long.strip()

    def register_abbreviation(self, abbr: str, full: str) -> None:
        """Register a field-value abbreviation, e.g. 'Cmaj' -> 'C major'."""
        if not abbr or not full:
            raise ValueError("abbr and full must be non-empty strings")
        self._abbreviations[abbr.strip().lower()] = full.strip()

    def resolve_command(self, token: str) -> str:
        """Resolve a command token to its canonical target."""
        return self._commands.get(token.strip().lower(), token)

    def resolve_alias(self, token: str) -> str:
        """Resolve an alias to its canonical entity name."""
        return self._aliases.get(token.strip().lower(), token)

    def resolve_abbreviation(self, token: str) -> str:
        """Resolve a field-value abbreviation to its full form."""
        return self._abbreviations.get(token.strip().lower(), token)

    def is_command(self, token: str) -> bool:
        """Return True if the token is a registered command alias."""
        return token.strip().lower() in self._commands

    def is_alias(self, token: str) -> bool:
        """Return True if the token is a registered alias."""
        return token.strip().lower() in self._aliases

    def is_abbreviation(self, token: str) -> bool:
        """Return True if the token is a registered abbreviation."""
        return token.strip().lower() in self._abbreviations

    @property
    def command_aliases(self) -> List[str]:
        """Return sorted command aliases."""
        return sorted(self._commands)

    @property
    def aliases(self) -> List[str]:
        """Return sorted aliases."""
        return sorted(self._aliases)

    @property
    def abbreviations(self) -> List[str]:
        """Return sorted abbreviations."""
        return sorted(self._abbreviations)

    def expand_tokens(self, text: str) -> List[str]:
        """Expand all recognized aliases in a whitespace-separated text."""
        parts = text.split()
        expanded = []
        for part in parts:
            if self.is_alias(part):
                expanded.append(self.resolve_alias(part))
            elif self.is_command(part):
                expanded.append(self.resolve_command(part))
            else:
                expanded.append(part)
        return expanded

    def parse_field_values(self, tokens: List[str]) -> Dict[str, str]:
        """Resolve each token as a field-value abbreviation."""
        result = {}
        for token in tokens:
            result[token] = self.resolve_abbreviation(token)
        return result


DEFAULT_COMMANDS: Tuple[Tuple[str, str], ...] = (
    ("ls", "list_sheets"),
    ("add", "add_sheet"),
    ("show", "show_sheet"),
    ("search", "search_sheets"),
    ("edit", "edit_sheet"),
    ("del", "delete_sheet"),
    ("all", "list_all"),
    ("help", "show_help"),
)

DEFAULT_ALIASES: Tuple[Tuple[str, str], ...] = (
    ("comp", "composer"),
    ("orch", "orchestration"),
    ("key", "key"),
    ("title", "title"),
    ("name", "title"),
    ("by", "composer"),
    ("for", "orchestration"),
    ("in", "key"),
)

DEFAULT_ABBREVIATIONS: Tuple[Tuple[str, str], ...] = (
    ("Cmaj", "C major"),
    ("Cmin", "C minor"),
    ("Gmaj", "G major"),
    ("Gmin", "G minor"),
    ("Dmaj", "D major"),
    ("Dmin", "D minor"),
    ("Fmaj", "F major"),
    ("Fmin", "F minor"),
    ("Amaj", "A major"),
    ("Amin", "A minor"),
    ("Emaj", "E major"),
    ("Emin", "E minor"),
    ("Sop", "Soprano"),
    ("Alto", "Alto"),
    ("Ten", "Tenor"),
    ("Bass", "Bass"),
    ("Pno", "Piano"),
    ("Str", "Strings"),
)
