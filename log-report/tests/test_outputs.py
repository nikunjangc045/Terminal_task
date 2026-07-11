import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    """Parse /app/report.json; failure here means no valid report was produced."""
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Criterion 1: total_requests is the integer count of requests (6)."""
    report = load_report()
    assert report["total_requests"] == 6, report.get("total_requests")


def test_unique_ips():
    """Criterion 2: unique_ips is the integer count of distinct client IPs (3)."""
    report = load_report()
    assert report["unique_ips"] == 3, report.get("unique_ips")


def test_top_path():
    """Criterion 3: top_path is the most frequent request path (/index.html)."""
    report = load_report()
    assert report["top_path"] == "/index.html", report.get("top_path")
