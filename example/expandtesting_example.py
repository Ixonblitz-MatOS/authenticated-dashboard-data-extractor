"""Standalone example script for Expand Testing authenticated login."""

from __future__ import annotations

import argparse
import csv
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Expand Testing login example")
    parser.add_argument("--headed", action="store_true", help="Run browser in headed mode")
    return parser.parse_args()


def write_csv(records: list[dict[str, str]], output_file: Path) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    if not records:
        return
    with output_file.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)


def write_json(records: list[dict[str, str]], output_file: Path) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(json.dumps(records, indent=2), encoding="utf-8")


def run_example(headed: bool) -> int:
    load_dotenv()

    base_url = "https://practice.expandtesting.com"
    username = os.getenv("EXPANDTESTING_USERNAME", "practice")
    password = os.getenv("EXPANDTESTING_PASSWORD", "SuperSecretPassword!")

    output_dir = Path("example/output")
    csv_path = output_dir / "expandtesting_output.csv"
    json_path = output_dir / "expandtesting_output.json"
    screenshot_path = output_dir / "expandtesting_secure_page.png"

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=not headed)
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto(f"{base_url}/login", wait_until="domcontentloaded")
            page.fill("input#username", username)
            page.fill("input#password", password)
            page.click("button[type='submit']")
            page.wait_for_url("**/secure", timeout=15_000)
            page.wait_for_selector("#flash", timeout=10_000)

            flash_message = page.locator("#flash").inner_text().strip()
            record = {
                "record_id": "secure-1",
                "account_name": "Expand Testing Demo",
                "amount": "0.00",
                "status": "authenticated",
                "source_page": page.url,
                "message": flash_message,
            }

            write_csv([record], csv_path)
            write_json([record], json_path)
            output_dir.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(screenshot_path), full_page=True)
            return 0
        except PlaywrightTimeoutError:
            output_dir.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(output_dir / "expandtesting_failure.png"), full_page=True)
            return 1
        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    cli_args = parse_args()
    raise SystemExit(run_example(headed=cli_args.headed))
