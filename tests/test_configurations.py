"""Test "configurations" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class ConfigurationsTest(RekonoCommandTest):
    """Test "configurations" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("configurations get 1", request="GET /api/configurations/1/"),
        CliCase(
            "configurations get", request="GET /api/configurations/", output=ENTITIES
        ),
        CliCase(
            "configurations get --tool 1 --process 2",
            request="GET /api/configurations/",
            data={"tool": 1, "process": 2},
            output=ENTITIES,
        ),
    ]
