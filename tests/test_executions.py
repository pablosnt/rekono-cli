"""Test "executions" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES, ENTITY


class ExecutionsTest(RekonoCommandTest):
    """Test "executions" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("executions get 1", request="GET /api/executions/1/"),
        CliCase("executions get", request="GET /api/executions/", output=ENTITIES),
        CliCase(
            "executions get --project 1 --target 2 --task 3 --process 4 --configuration 5 --tool 6 --status Completed",
            request="GET /api/executions/",
            data={
                "project": 1,
                "target": 2,
                "task": 3,
                "process": 4,
                "configuration": 5,
                "tool": 6,
                "status": "Completed",
            },
            output=ENTITIES,
        ),
        CliCase(
            "executions report 1 -o report.json",
            request="GET /api/executions/1/report/",
            output="File saved in report.json",
            saved={"report.json": ENTITY},
        ),
        CliCase(
            "executions report 1 -o report.json --status-code",
            request="GET /api/executions/1/report/",
            output="200",
            saved={"report.json": ENTITY},
        ),
        CliCase(
            "executions report 1 -o report.json --quiet",
            request="GET /api/executions/1/report/",
            output="",
            saved={"report.json": ENTITY},
        ),
    ]
