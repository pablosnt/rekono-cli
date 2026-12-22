"""Test "processes" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class ProcessesTest(RekonoCommandTest):
    """Test "processes" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("processes get 1", request="GET /api/processes/1/"),
        CliCase("processes get", request="GET /api/processes/", output=ENTITIES),
        CliCase(
            "processes get --configuration 1 --tool 2 --tag test",
            request="GET /api/processes/",
            data={"configuration": 1, "tool": 2, "tag": "test"},
            output=ENTITIES,
        ),
        CliCase(
            "processes create --name a --description b --tag c",
            request="POST /api/processes/",
            data={"name": "a", "description": "b", "tags": ["c"]},
        ),
        CliCase(
            "processes update 1 --name a --description b --tag c",
            request="PUT /api/processes/1/",
            data={"name": "a", "description": "b", "tags": ["c"]},
        ),
        CliCase(
            "processes update 1 --name a --description b",
            request="PUT /api/processes/1/",
            data={"name": "a", "description": "b", "tags": []},
        ),
        CliCase("processes delete 1", request="DELETE /api/processes/1/", output=[]),
    ]
