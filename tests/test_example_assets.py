from pathlib import Path
import json


def test_example_output_files_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    csv_file = root / "example" / "output" / "expandtesting_output.csv"
    json_file = root / "example" / "output" / "expandtesting_output.json"
    assert csv_file.exists()
    assert json_file.exists()


def test_example_json_is_valid() -> None:
    root = Path(__file__).resolve().parents[1]
    json_file = root / "example" / "output" / "expandtesting_output.json"
    payload = json.loads(json_file.read_text(encoding="utf-8"))
    assert isinstance(payload, list)
    assert payload
    assert payload[0]["status"] == "authenticated"
