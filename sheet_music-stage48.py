# === Stage 48: Роли доступа ===
# Project: SheetMusic
import functools


class Role:
    """Base class for all roles."""

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"<Role {self.name}>"


class Reader(Role):
    """A reader can only read data, no changes allowed."""

    def __init__(self, name="reader"):
        super().__init__(name)


class Editor(Role):
    """An editor can read and modify data."""

    def __init__(self, name="editor"):
        super().__init__(name)


MUTATING_OPERATIONS = {
    "update_title",
    "update_composer",
    "update_ensemble",
    "update_key",
    "create_performance",
    "delete_piece",
    "delete_composer",
    "delete_ensemble",
    "delete_key",
}


def require_role(role, allowed_roles):
    """Return True if role is allowed to perform mutating operations."""
    return isinstance(role, allowed_roles)


def can_mutate(role, operation):
    """Check if a role can perform a specific mutating operation."""
    if operation not in MUTATING_OPERATIONS:
        return True
    return isinstance(role, Editor)


def authorize(role, operation):
    """Raise PermissionError if the role cannot perform the operation."""
    if not can_mutate(role, operation):
        raise PermissionError(
            f"Role '{role.name}' is not allowed to perform '{operation}'"
        )
    return True


@functools.wraps
def with_authorization(operation):
    """Decorator to authorize a mutating operation before execution."""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            role = args[0] if args else kwargs.get("role")
            if role is None:
                raise PermissionError("No role provided for authorization")
            authorize(role, operation)
            return func(*args, **kwargs)
        return wrapper
    return decorator
