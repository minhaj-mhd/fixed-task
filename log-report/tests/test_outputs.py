import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    for line in LOG.read_text().splitlines():
        if not line.strip():
            continue

        total += 1
        ips.add(line.split()[0])

        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


EXPECTED = expected_report()


def load_report():
    assert REPORT.exists(), "report.json not found"

    with REPORT.open() as f:
        report = json.load(f)

    return report


def test_success_criterion_1():
    """Success criterion 1: report contains the total number of requests."""
    report = load_report()
    assert report["total_requests"] == EXPECTED["total_requests"]


def test_success_criterion_2():
    """Success criterion 2: report contains the number of unique client IPs."""
    report = load_report()
    assert report["unique_ips"] == EXPECTED["unique_ips"]


def test_success_criterion_3():
    """Success criterion 3: report contains the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == EXPECTED["top_path"]