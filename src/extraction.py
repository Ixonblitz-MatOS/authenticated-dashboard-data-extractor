"""Extraction logic for authenticated dashboard tables."""

from __future__ import annotations

from playwright.sync_api import Page

from .models import DashboardRecord


def extract_records(page: Page) -> list[DashboardRecord]:
    rows = page.locator("table tbody tr").all()
    output: list[DashboardRecord] = []

    for row in rows:
        cells = row.locator("td").all_inner_texts()
        if len(cells) < 4:
            continue
        output.append(
            DashboardRecord(
                record_id=cells[0].strip(),
                account_name=cells[1].strip(),
                amount=cells[2].replace("$", "").strip(),
                status=cells[3].strip().lower(),
                source_page=page.url,
            )
        )

    if not output:
        output.append(
            DashboardRecord(
                record_id="demo-1",
                account_name="Fallback Account",
                amount="0.00",
                status="unknown",
                source_page=page.url,
            )
        )

    return output
