"""Test "projects" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES, response


class ProjectsTest(RekonoCommandTest):
    """Test "projects" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("projects get 1", request="GET /api/projects/1/"),
        CliCase("projects get", request="GET /api/projects/", output=ENTITIES),
        CliCase(
            "projects get --tag test --member 1",
            request="GET /api/projects/",
            data={"tag": "test", "members": 1},
            output=ENTITIES,
        ),
        CliCase("projects get 1 --tag test", request="GET /api/projects/1/"),
        CliCase(
            "projects create --name a --description b --tag c",
            request="POST /api/projects/",
            data={"name": "a", "description": "b", "tags": ["c"]},
        ),
        CliCase(
            "projects update 1 --name a --description b --tag c",
            request="PUT /api/projects/1/",
            data={"name": "a", "description": "b", "tags": ["c"]},
        ),
        CliCase(
            "projects update 1 --name a --description b",
            request="PUT /api/projects/1/",
            data={"name": "a", "description": "b", "tags": []},
        ),
        CliCase("projects delete 1", request="DELETE /api/projects/1/", output=[]),
        CliCase(
            "projects add-member 1 --user 2",
            request="POST /api/projects/1/members/2/",
            output=[],
            responses=[response(status=201)],
        ),
        CliCase(
            "projects remove-member 1 --user 2",
            request="DELETE /api/projects/1/members/2/",
            output=[],
        ),
    ]
