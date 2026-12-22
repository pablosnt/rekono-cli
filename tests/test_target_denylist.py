"""Test "target-denylist" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class TargetDenylistTest(RekonoCommandTest):
    """Test "target-denylist" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("target-denylist get 1", request="GET /api/target-denylist/1/"),
        CliCase(
            "target-denylist get", request="GET /api/target-denylist/", output=ENTITIES
        ),
        CliCase(
            "target-denylist get --search local --order-by -id",
            request="GET /api/target-denylist/",
            data={"search": "local", "ordering": "-id"},
            output=ENTITIES,
        ),
        CliCase(
            "target-denylist create --target localhost",
            request="POST /api/target-denylist/",
            data={"target": "localhost"},
        ),
        CliCase(
            "target-denylist update 1 --target '127.*'",
            request="PUT /api/target-denylist/1/",
            data={"target": "127.*"},
        ),
        CliCase(
            "target-denylist delete 1",
            request="DELETE /api/target-denylist/1/",
            output=[],
        ),
    ]
