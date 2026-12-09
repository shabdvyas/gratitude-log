#!/usr/bin/env python3
"""Gratitude Log - record things you are grateful for each day.

Data is stored as JSON in gratitude_data.json (or the path given with --data).
"""
import argparse
import json
import os
import re
import tempfile
from collections import Counter
from datetime import date, timedelta

DEFAULT_DATA = "gratitude_data.json"
STOPWORDS = {"i", "am", "the", "a", "an", "and", "for", "my", "to", "of", "in", "is", "it", "me", "so", "very"}


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, entries):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)


def add_entry(path, text):
    entries = load(path)
    entries.append({"date": date.today().isoformat(), "text": text})
    save(path, entries)
    today_count = sum(1 for e in entries if e["date"] == date.today().isoformat())
    print(f"Grateful for: {text}")
    print(f"That is gratitude #{today_count} today.")


def show_list(path):
    entries = load(path)
    if not entries:
        print("No gratitude entries yet. Use 'add' to log your first one.")
        return
    current_day = None
    for e in entries:
        if e["date"] != current_day:
            current_day = e["date"]
            print(f"{current_day}:")
        print(f"  - {e['text']}")


def show_stats(entries):
    if not entries:
        print("No gratitude entries yet.")
        return
    dates = sorted({e["date"] for e in entries})
    streak = 0
    day = date.today()
    date_set = set(dates)
    while day.isoformat() in date_set:
        streak += 1
        day -= timedelta(days=1)
    words = []
    for e in entries:
        words += [w for w in re.findall(r"[a-z]+", e["text"].lower()) if w not in STOPWORDS]
    print(f"Total gratitudes logged: {len(entries)}")
    print(f"Days logged: {len(dates)}")
    print(f"Average per day: {len(entries) / len(dates):.1f}")
    print(f"Current streak: {streak} day(s)")
    if words:
        print("Most mentioned words:", dict(Counter(words).most_common(5)))


def demo():
    sample = [
        {"date": "2026-12-03", "text": "My family supporting my studies"},
        {"date": "2026-12-03", "text": "A sunny morning walk"},
        {"date": "2026-12-04", "text": "My teacher explaining a hard topic patiently"},
        {"date": "2026-12-04", "text": "Good food at home"},
        {"date": "2026-12-05", "text": "Finishing my coding project"},
        {"date": "2026-12-05", "text": "My friends cheering me up"},
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "gratitude_data.json")
        save(path, sample)
        print("=== Gratitude Log demo ===")
        show_list(path)
        print()
        show_stats(load(path))


def main():
    parser = argparse.ArgumentParser(description="Gratitude Log - record what you are grateful for.")
    parser.add_argument("--data", default=DEFAULT_DATA, help="Path to the JSON data file")
    sub = parser.add_subparsers(dest="command")
    p_add = sub.add_parser("add", help="Add one thing you are grateful for")
    p_add.add_argument("text", help="What you are grateful for")
    sub.add_parser("list", help="List all gratitude entries")
    sub.add_parser("stats", help="Show gratitude statistics")
    sub.add_parser("demo", help="Run a demo with sample data")
    args = parser.parse_args()
    if args.command == "add":
        add_entry(args.data, args.text)
    elif args.command == "list":
        show_list(args.data)
    elif args.command == "stats":
        show_stats(load(args.data))
    elif args.command == "demo":
        demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
