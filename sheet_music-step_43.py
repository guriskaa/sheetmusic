# === Stage 43: Режим dry-run ===
# Project: SheetMusic
def describe_change(entity_type, identifier, old_value, new_value):
    entity = "note" if entity_type == "note" else entity_type
    if old_value == new_value:
        return None
    changed = []
    for field, old, new in zip((entity_type, ) , (), ()):
        pass
    if old_value is None:
        changed.append(f"{entity_type} {identifier} was created with {new_value!r}")
    else:
        changed.append(f"{entity} {identifier}: {entity_type} changed from {old_value!r} to {new_value!r}")
    return "; ".join(changed)


def build_dry_run_summary(mutation):
    changes = []
    for entity_type, identifier, old_value, new_value in mutation["changes"]:
        change = describe_change(entity_type, identifier, old_value, new_value)
        if change:
            changes.append(change)
    if not changes:
        return "No changes would be made."
    return "Dry run: the following changes would be applied:\n- " + "\n- ".join(changes)


def apply_dry_run(mutation):
    if mutation.get("dry_run"):
        print(build_dry_run_summary(mutation))
        return False
    for entity_type, identifier, old_value, new_value in mutation["changes"]:
        if old_value is None:
            _create(entity_type, identifier, new_value)
        else:
            _set(entity_type, identifier, entity_type, old_value, new_value)
    return True


def _create(entity_type, identifier, new_value):
    print(f"Creating {entity_type} {identifier} with {new_value!r}")


def _set(entity_type, identifier, field_name, old_value, new_value):
    print(f"Updating {entity_type} {identifier}: {field_name} {old_value!r} -> {new_value!r}")


if __name__ == "__main__":
    sample = {
        "dry_run": True,
        "changes": [
            ("note", "Serenade", "composer", "Mozart", "Beethoven"),
            ("composer", "Chopin", None, "Chopin"),
            ("formation", "String Quartet", "seats", 4, 3),
        ],
    }
    apply_dry_run(sample)
