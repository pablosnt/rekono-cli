"""Test "steps" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class StepsTest(RekonoCommandTest):
    """Test "steps" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("steps get 1", request="GET /api/steps/1/"),
        CliCase("steps get", request="GET /api/steps/", output=ENTITIES),
        CliCase(
            "steps get --process 1 --configuration 2 --tool 3",
            request="GET /api/steps/",
            data={"process": 1, "configuration": 2, "tool": 3},
            output=ENTITIES,
        ),
        CliCase(
            "steps create --process 1 --configuration 2",
            request="POST /api/steps/",
            data={"process_id": 1, "configuration_id": 2},
        ),
        CliCase("steps delete 1", request="DELETE /api/steps/1/", output=[]),
    ]
