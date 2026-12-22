"""Test "target-ports" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class TargetPortsTest(RekonoCommandTest):
    """Test "target-ports" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("target-ports get 1", request="GET /api/target-ports/1/"),
        CliCase("target-ports get", request="GET /api/target-ports/", output=ENTITIES),
        CliCase(
            "target-ports get --project 1 --target 2 --port 80",
            request="GET /api/target-ports/",
            data={"project": 1, "target": 2, "port": 80},
            output=ENTITIES,
        ),
        CliCase(
            "target-ports create --target 1 --port 80",
            request="POST /api/target-ports/",
            data={"target": 1, "port": 80},
        ),
        CliCase(
            "target-ports create --target 1 --port 80 --path /app",
            request="POST /api/target-ports/",
            data={"target": 1, "port": 80, "path": "/app"},
        ),
        CliCase(
            "target-ports delete 1", request="DELETE /api/target-ports/1/", output=[]
        ),
    ]
