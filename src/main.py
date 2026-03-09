"""Entrypoint for authenticated dashboard extraction."""

from __future__ import annotations

import argparse
import logging
import os

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

from .dashboard import open_orders_page
from .extraction import extract_records
from .exports import export_csv, export_json
from .session import create_context, ensure_session


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract structured data from authenticated dashboards")
    parser.add_argument("--output", default="data/output/dashboard_records")
    parser.add_argument("--headed", action="store_true")
    return parser.parse_args()


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("dashboard_extractor")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)
    return logger


def main() -> int:
    load_dotenv()
    args = parse_args()
    logger = setup_logger()

    username = os.getenv("APP_USERNAME", "")
    password = os.getenv("APP_PASSWORD", "")
    base_url = os.getenv("BASE_URL", "https://example-dashboard.local")
    timeout_ms = int(os.getenv("TIMEOUT_MS", "30000"))
    state_file = "storage/auth_state.json"

    if not username or not password:
        raise SystemExit("APP_USERNAME and APP_PASSWORD are required")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=not args.headed)
        context = create_context(browser, state_file, timeout_ms)

        ensure_session(context, state_file, base_url, username, password, timeout_ms, logger)
        page = context.new_page()

        try:
            open_orders_page(page, base_url)
            records = extract_records(page)
            export_csv(records, f"{args.output}.csv")
            export_json(records, f"{args.output}.json")
            logger.info("Extraction completed with %d records", len(records))
        except Exception:
            screenshot_path = "screenshots/failure.png"
            page.screenshot(path=screenshot_path, full_page=True)
            logger.exception("Extraction failed; screenshot saved to %s", screenshot_path)
            return 1
        finally:
            page.close()
            context.close()
            browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
