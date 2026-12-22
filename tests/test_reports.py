"""Test "reports" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES, ENTITY


class ReportsTest(RekonoCommandTest):
    """Test "reports" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("reports get 1", request="GET /api/reports/1/"),
        CliCase("reports get", request="GET /api/reports/", output=ENTITIES),
        CliCase(
            "reports get --project 1 --target 2 --task 3 --format json --status Ready",
            request="GET /api/reports/",
            data={
                "project": 1,
                "target": 2,
                "task": 3,
                "report_format": "json",
                "status": "Ready",
            },
            output=ENTITIES,
        ),
        CliCase(
            "reports create --project 1",
            request="POST /api/reports/",
            data={
                "project": 1,
                "format": "pdf",
                "only_true_positives": False,
                "include_findings_from_user_input": False,
                "finding_types": [],
            },
        ),
        CliCase(
            "reports create --target 1 --task 2 --format json --only-true-positives --include-user-input --finding Host --finding Port",
            request="POST /api/reports/",
            data={
                "target": 1,
                "task": 2,
                "format": "json",
                "only_true_positives": True,
                "include_findings_from_user_input": True,
                "finding_types": ["Host", "Port"],
            },
        ),
        CliCase("reports delete 1", request="DELETE /api/reports/1/", output=[]),
        CliCase(
            "reports download 1 -o report.json",
            request="GET /api/reports/1/download/",
            output="File saved in report.json",
            saved={"report.json": ENTITY},
        ),
    ]
