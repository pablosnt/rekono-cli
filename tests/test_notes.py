"""Test "notes" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class NotesTest(RekonoCommandTest):
    """Test "notes" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("notes get 1", request="GET /api/notes/1/"),
        CliCase("notes get", request="GET /api/notes/", output=ENTITIES),
        CliCase(
            "notes get --project 1 --target 2 --task 3 --tag test",
            request="GET /api/notes/",
            data={"project": 1, "target": 2, "task": 3, "tag": "test"},
            output=ENTITIES,
        ),
        CliCase(
            "notes create --project 1 --title Test --body '# Test' --tag a --tag b --public --target 2 --task 3 --osint 4 --host 5 --port 6 --path 7 --credential 8 --technology 9 --vulnerability 10 --exploit 11",
            request="POST /api/notes/",
            data={
                "project": 1,
                "title": "Test",
                "body": "# Test",
                "tags": ["a", "b"],
                "public": True,
                "target_id": 2,
                "task_id": 3,
                "osint_id": 4,
                "host_id": 5,
                "port_id": 6,
                "path_id": 7,
                "credential_id": 8,
                "technology_id": 9,
                "vulnerability_id": 10,
                "exploit_id": 11,
            },
        ),
        CliCase(
            "notes update 1 --project 1 --title New --private --tag a",
            request="PUT /api/notes/1/",
            data={"project": 1, "title": "New", "public": False, "tags": ["a"]},
        ),
        CliCase(
            "notes update 1 --project 1 --title New --public --tag a --tag b --target 2",
            request="PUT /api/notes/1/",
            data={
                "project": 1,
                "title": "New",
                "public": True,
                "tags": ["a", "b"],
                "target_id": 2,
            },
        ),
        CliCase(
            "notes update 1 --project 1 --title New --tag a", output=None, exit_code=2
        ),
        CliCase(
            "notes update 1 --project 1 --title New --private",
            request="PUT /api/notes/1/",
            data={"project": 1, "title": "New", "public": False, "tags": []},
        ),
        CliCase("notes delete 1", request="DELETE /api/notes/1/", output=[]),
        CliCase("notes fork 1", request="POST /api/notes/1/fork/"),
    ]
