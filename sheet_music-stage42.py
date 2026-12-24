# === Stage 42: Подкоманды изменения ===
# Project: SheetMusic
import argparse

def add_edit_parser(subparsers):
    sub = subparsers.add_parser("edit", help="Edit an existing work")
    sub.add_argument("work_id", help="Unique identifier of the work to edit")
    sub.add_argument("--title", help="New title")
    sub.add_argument("--composer", help="New composer")
    sub.add_argument("--ensemble", help="New ensemble")
    sub.add_argument("--key", help="New key signature")

def add_delete_parser(subparsers):
    sub = subparsers.add_parser("delete", help="Delete a work by id")
    sub.add_argument("work_id", help="Unique identifier of the work to delete")

def add_report_parser(subparsers):
    sub = subparsers.add_parser("report", help="Print a summary report")
    sub.add_argument("--composer", help="Filter report by composer name")
    sub.add_argument("--key", help="Filter report by key signature")

def build_arg_parser():
    parser = argparse.ArgumentParser(description="SheetMusic notation library")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    list_parser = subparsers.add_parser("list", help="List all works")
    list_parser.add_argument("--composer", help="Filter by composer name")
    list_parser.add_argument("--ensemble", help="Filter by ensemble")
    list_parser.add_argument("--key", help="Filter by key signature")

    add_edit_parser(subparsers)
    add_delete_parser(subparsers)
    add_report_parser(subparsers)

    return parser

def parse_work_args(args):
    return {
        "title": args.title,
        "composer": args.composer,
        "ensemble": args.ensemble,
        "key": args.key,
    }

def build_report(work_list, composer=None, key=None):
    rows = []
    for work in work_list:
        if composer and work["composer"] != composer:
            continue
        if key and work["key"] != key:
            continue
        rows.append((work["composer"], work["title"], work["ensemble"], work["key"]))
    return rows
