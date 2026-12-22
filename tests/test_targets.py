"""Test "targets" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class TargetsTest(RekonoCommandTest):
    """Test "targets" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("targets get 1", request="GET /api/targets/1/"),
        CliCase("targets get", request="GET /api/targets/", output=ENTITIES),
        CliCase(
            "targets get --project 1 --type Domain",
            request="GET /api/targets/",
            data={"project": 1, "type": "Domain"},
            output=ENTITIES,
        ),
        CliCase(
            "targets create --project 1 --target 10.10.10.10",
            request="POST /api/targets/",
            data={"project": 1, "target": "10.10.10.10"},
        ),
        CliCase("targets delete 1", request="DELETE /api/targets/1/", output=[]),
    ]
