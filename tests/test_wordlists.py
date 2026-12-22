"""Test "wordlists" CLI command."""

from pathlib import Path
from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES, response

FILE = Path(__file__).absolute()


class WordlistsTest(RekonoCommandTest):
    """Test "wordlists" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("wordlists get 1", request="GET /api/wordlists/1/"),
        CliCase("wordlists get", request="GET /api/wordlists/", output=ENTITIES),
        CliCase(
            "wordlists get --page 2 --limit 50",
            request="GET /api/wordlists/",
            output=ENTITIES,
        ),
        CliCase(
            "wordlists get --all-pages --limit 2",
            request="GET /api/wordlists/",
            output=[*ENTITIES[:2], *ENTITIES[:1]],
            responses=[
                response({"count": 3, "results": ENTITIES[:2]}),
                response({"count": 3, "results": ENTITIES[:1]}),
            ],
        ),
        CliCase("wordlists get --all-pages --page 2", output=None, exit_code=2),
        CliCase("wordlists get --limit 0", output=None, exit_code=2),
        CliCase("wordlists get --limit 1001", output=None, exit_code=2),
        CliCase(
            "wordlists get --type Subdomain",
            request="GET /api/wordlists/",
            data={"type": "Subdomain"},
            output=ENTITIES,
        ),
        CliCase(
            f"wordlists create -n test -f '{FILE}'",
            request="POST /api/wordlists/",
            data={"name": "test", "type": "Endpoint"},
        ),
        CliCase(
            "wordlists update 1 -n test -t Subdomain",
            request="PUT /api/wordlists/1/",
            data={"name": "test", "type": "Subdomain"},
        ),
        CliCase("wordlists update 1 -n test", output=None, exit_code=2),
        CliCase("wordlists delete 1", request="DELETE /api/wordlists/1/", output=[]),
    ]
