import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_exists():
    assert REPORT.exists(), "report.json was not created"


def test_report_is_valid_json():
    data = json.loads(REPORT.read_text())

    assert isinstance(data, dict)

    required = [
        "total_requests",
        "unique_ips",
        "methods",
        "status_codes",
        "top_path",
    ]

    for key in required:
        assert key in data, f"Missing key: {key}"