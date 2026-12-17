# === Stage 30: Ротация резервных копий ===
# Project: SheetMusic
import os
import shutil
import time


def rotate_backup(source_path, backup_dir, max_backups):
    """Rotate backups of source_path in backup_dir, keeping only the last N.

    Creates a timestamped copy, then removes older backups so that at most
    max_backups files remain.
    """
    os.makedirs(backup_dir, exist_ok=True)
    if not os.path.exists(source_path):
        return

    timestamp = time.strftime("%Y%m%d-%H%M%S")
    backup_path = os.path.join(backup_dir, "backup-%s" % timestamp)
    shutil.copy2(source_path, backup_path)

    older = sorted(
        f for f in os.listdir(backup_dir)
        if f.startswith("backup-") and f != os.path.basename(backup_path)
    )
    while len(older) > max_backups:
        removed = older.pop(0)
        file_to_delete = os.path.join(backup_dir, removed)
        try:
            os.remove(file_to_delete)
        except OSError:
            pass


def list_backups(backup_dir):
    """Return a list of backup filenames sorted from oldest to newest."""
    if not os.path.isdir(backup_dir):
        return []
    files = [
        f for f in os.listdir(backup_dir)
        if f.startswith("backup-")
    ]
    return sorted(files)


def prune_backups(backup_dir, max_backups):
    """Delete backups beyond the last max_backups entries."""
    older = list_backups(backup_dir)
    while len(older) > max_backups:
        old_name = older.pop(0)
        file_to_delete = os.path.join(backup_dir, old_name)
        try:
            os.remove(file_to_delete)
        except OSError:
            pass


def backup_data(data_path, backup_dir, max_backups):
    """Back up a data file, rotating so that only the last N backups remain."""
    rotate_backup(data_path, backup_dir, max_backups)
    return list_backups(backup_dir)
