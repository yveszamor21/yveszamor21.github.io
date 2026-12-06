"""Offline replay of invented SSH authentication events. No network access."""
import csv
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path


def alerts(rows):
    windows = defaultdict(deque)
    for row in sorted(rows, key=lambda item: item["time_utc"]):
        if row["outcome"] != "failed":
            continue
        stamp = datetime.strptime(row["time_utc"], "%H:%M:%S")
        window = windows[row["source"]]
        while window and (stamp - window[0]).total_seconds() > 300:
            window.popleft()
        window.append(stamp)
        if len(window) == 5:
            yield row["time_utc"], row["source"]


if __name__ == "__main__":
    with Path(__file__).with_name("sample-ssh-events.csv").open(newline="", encoding="utf-8") as stream:
        for timestamp, source in alerts(csv.DictReader(stream)):
            print(f"{timestamp} UTC {source}: 5 failures in the last 5 minutes")
