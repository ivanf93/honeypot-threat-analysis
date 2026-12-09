"""Summarize Cowrie login outcomes without retaining event contents."""
import argparse
import csv
import json
from collections import Counter
from datetime import datetime


def aggregate(lines):
    counts = Counter()
    for line in lines:
        try:
            event = json.loads(line)
            event_id = event.get("eventid")
            if event_id not in ("cowrie.login.failed", "cowrie.login.success"):
                continue
            timestamp = datetime.fromisoformat(event["timestamp"])
            if timestamp.tzinfo is None:
                continue
            day = timestamp.utctimetuple()
            date = f"{day.tm_year:04d}-{day.tm_mon:02d}-{day.tm_mday:02d}"
            counts[date, event_id.rsplit(".", 1)[1]] += 1
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=argparse.FileType("r", encoding="utf-8"))
    parser.add_argument("output", type=argparse.FileType("w", encoding="utf-8"))
    args = parser.parse_args()
    writer = csv.writer(args.output, lineterminator="\n")
    writer.writerow(("day_utc", "outcome", "count"))
    for (day, outcome), count in sorted(aggregate(args.input).items()):
        writer.writerow((day, outcome, count))


if __name__ == "__main__":
    main()
