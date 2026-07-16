import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# For successful verification, we expect to see a reward of 1 in /logs/verifier/reward.txt.
TOTAL_REQUESTS = 6
UNIQUE_IPS = 3
TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_format():
    report = _load_report()
    assert isinstance(report, dict)
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    report = _load_report()
    assert isinstance(report["total_requests"], int)
    assert report["total_requests"] == TOTAL_REQUESTS


def test_unique_ips():
    report = _load_report()
    assert isinstance(report["unique_ips"], int)
    assert report["unique_ips"] == UNIQUE_IPS


def test_top_path():
    report = _load_report()
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == TOP_PATH