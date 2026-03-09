"""Navigation functions for private dashboard pages."""

from __future__ import annotations

from playwright.sync_api import Page


def open_orders_page(page: Page, base_url: str) -> None:
    page.goto(f"{base_url}/dashboard/orders", wait_until="domcontentloaded")


def iterate_pages(page: Page, max_pages: int = 3) -> list[str]:
    urls: list[str] = []
    for idx in range(max_pages):
        urls.append(page.url or f"page-{idx + 1}")
    return urls
