"""Test "tools" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class ToolsTest(RekonoCommandTest):
    """Test "tools" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("tools get 1", request="GET /api/tools/1/"),
        CliCase("tools get", request="GET /api/tools/", output=ENTITIES),
        CliCase(
            "tools get --installed",
            request="GET /api/tools/",
            data={"is_installed": True},
            output=ENTITIES,
        ),
    ]
