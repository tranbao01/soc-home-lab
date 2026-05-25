#!/usr/bin/env python3
"""Summarize exported Wazuh alerts from JSON, JSONL, or CSV."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any, Iterable


def nested_get(data: dict[str, Any], *paths: str) -> Any:
    for path in paths:
        current: Any = data
        for part in path.split("."):
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                current = None
                break
        if current not in (None, ""):
            return current
    return None


def load_json(path: Path) -> list[dict[str, Any]]:
    raw = path.read_text(encoding="utf-8")
    stripped = raw.strip()
    if not stripped:
        return []

    if stripped.startswith("["):
        data = json.loads(stripped)
        return [item for item in data if isinstance(item, dict)]

    alerts: list[dict[str, Any]] = []
    for line in stripped.splitlines():
        line = line.strip()
        if not line:
            continue
        item = json.loads(line)
        if isinstance(item, dict):
            alerts.append(item)
    return alerts


def load_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def load_alerts(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return load_csv(path)
    if suffix in {".json", ".jsonl", ".ndjson"}:
        return load_json(path)
    raise ValueError(f"Unsupported file type: {suffix}. Use JSON, JSONL, NDJSON, or CSV.")


def first_value(alert: dict[str, Any], *paths: str, default: str = "Unknown") -> str:
    value = nested_get(alert, *paths)
    if value is None:
        return default
    return str(value)


def print_counter(title: str, counter: Counter[str], limit: int) -> None:
    print(f"\n{title}:")
    if not counter:
        print("  No data found")
        return
    for value, count in counter.most_common(limit):
        print(f"  {value} - {count}")


def summarize(alerts: Iterable[dict[str, Any]], limit: int) -> None:
    source_ips: Counter[str] = Counter()
    alert_types: Counter[str] = Counter()
    users: Counter[str] = Counter()
    severities: Counter[str] = Counter()
    agents: Counter[str] = Counter()

    failed_login_count = 0
    highest_level = -1
    highest_alert = "Unknown"

    for alert in alerts:
        source_ip = first_value(
            alert,
            "data.srcip",
            "data.src_ip",
            "source.ip",
            "srcip",
            "src_ip",
        )
        if source_ip != "Unknown":
            source_ips[source_ip] += 1

        description = first_value(alert, "rule.description", "description", "alert", default="Unknown alert")
        alert_types[description] += 1

        user = first_value(
            alert,
            "data.dstuser",
            "data.srcuser",
            "data.user",
            "user.name",
            "win.eventdata.user",
            "username",
        )
        if user != "Unknown":
            users[user] += 1

        level_text = first_value(alert, "rule.level", "level", "severity", default="Unknown")
        severities[level_text] += 1

        agent = first_value(alert, "agent.name", "agent", "hostname")
        if agent != "Unknown":
            agents[agent] += 1

        lowered = description.lower()
        if "failed" in lowered and ("ssh" in lowered or "login" in lowered or "authentication" in lowered):
            failed_login_count += 1

        try:
            level = int(level_text)
        except ValueError:
            level = -1
        if level > highest_level:
            highest_level = level
            highest_alert = description

    print("Wazuh Alert Summary")
    print("===================")
    print(f"Total alerts: {sum(alert_types.values())}")
    print(f"Failed login related alerts: {failed_login_count}")
    if highest_level >= 0:
        print(f"Highest severity alert: level {highest_level} - {highest_alert}")

    print_counter("Top Source IPs", source_ips, limit)
    print_counter("Most Common Alert Types", alert_types, limit)
    print_counter("Most Targeted or Active Users", users, limit)
    print_counter("Alerts by Severity", severities, limit)
    print_counter("Alerts by Agent", agents, limit)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize exported Wazuh alerts.")
    parser.add_argument("alert_file", type=Path, help="Path to Wazuh alerts export in JSON, JSONL, NDJSON, or CSV format.")
    parser.add_argument("--limit", type=int, default=10, help="Number of top results to show per section.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.alert_file.exists():
        print(f"File not found: {args.alert_file}")
        return 1

    alerts = load_alerts(args.alert_file)
    summarize(alerts, args.limit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

