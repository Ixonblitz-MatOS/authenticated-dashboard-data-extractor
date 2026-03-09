"""Session state validation and persistence."""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import Browser, BrowserContext, TimeoutError as PlaywrightTimeoutError

from .auth import login


def create_context(browser: Browser, state_file: str, timeout_ms: int) -> BrowserContext:
    state_path = Path(state_file)
    if state_path.exists() and state_path.stat().st_size > 2:
        context = browser.new_context(storage_state=str(state_path), accept_downloads=True)
    else:
        context = browser.new_context(accept_downloads=True)

    context.set_default_timeout(timeout_ms)
    return context


def ensure_session(context: BrowserContext, state_file: str, base_url: str, username: str, password: str, timeout_ms: int, logger) -> None:
    page = context.new_page()
    page.goto(f"{base_url}/dashboard", wait_until="domcontentloaded")

    try:
        page.wait_for_selector("text=Dashboard", timeout=4_000)
        logger.info("Existing session validated")
    except PlaywrightTimeoutError:
        logger.info("Session expired or missing; re-authenticating")
        login(page, base_url, username, password, timeout_ms, logger)
        context.storage_state(path=state_file)
        logger.info("Updated storage state at %s", state_file)
    finally:
        page.close()
