"""Authentication helpers for protected dashboards."""

from __future__ import annotations

import logging

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


class AuthError(RuntimeError):
    """Raised when login cannot be completed."""


def login(page: Page, base_url: str, username: str, password: str, timeout_ms: int, logger: logging.Logger) -> None:
    page.goto(f"{base_url}/login", wait_until="domcontentloaded")
    page.fill('input[name="username"]', username)
    page.fill('input[name="password"]', password)
    page.click('button[type="submit"]')

    try:
        page.wait_for_selector("text=Dashboard", timeout=timeout_ms)
        logger.info("Authentication successful")
    except PlaywrightTimeoutError as exc:
        raise AuthError("Login failed; dashboard marker not found") from exc
