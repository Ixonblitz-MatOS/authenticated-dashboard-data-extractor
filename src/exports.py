"""Export layer for dashboard records."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from .models import DashboardRecord


def export_csv(records: list[DashboardRecord], output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    rows = [record.model_dump() for record in records]
    if not rows:
        return
    headers = list(rows[0].keys())
    with Path(output_path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def export_json(records: list[DashboardRecord], output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    payload = [record.model_dump() for record in records]
    Path(output_path).write_text(json.dumps(payload, indent=2), encoding="utf-8")
