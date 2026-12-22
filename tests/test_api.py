"""Test "api" CLI command."""

from pathlib import Path
from typing import Any, ClassVar

import click
from requests.exceptions import ConnectionError, ReadTimeout, SSLError

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES, ENTITY, response, to_json

FILE = Path(__file__).absolute()


def page(first: int, last: int, total: int) -> dict[str, Any]:
    return {"count": total, "results": [{"id": id} for id in range(first, last + 1)]}


class ApiTest(RekonoCommandTest):
    """Test "api" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        # Requests
        CliCase(
            "api get -p key1=value1 -p invalid entities/1",
            request="GET /api/entities/1/",
            data={"key1": "value1"},
        ),
        CliCase(
            "api get https://ignored.test/api/entities/1/?key=value",
            request="GET /api/entities/1/",
        ),
        CliCase(
            "api get entities",
            request="GET /api/entities/",
            output=ENTITIES,
            responses=[response(ENTITIES)],
        ),
        CliCase(
            'api post -b \'{"name": "test"}\' entities',
            request="POST /api/entities/",
            data={"name": "test"},
        ),
        CliCase(
            f"api post -b '{{\"name\": \"test\"}}' -f '{FILE}' entities",
            request="POST /api/entities/",
            data={"name": "test"},
        ),
        CliCase(
            'api put -b \'{"name": "test"}\' entities/1',
            request="PUT /api/entities/1/",
            data={"name": "test"},
        ),
        CliCase("api delete entities/1", request="DELETE /api/entities/1/", output=[]),
        CliCase(
            "api get -h key=value --no-verify entities/1",
            request="GET /api/entities/1/",
        ),
        # Output
        CliCase(
            "api get --show-headers entities/1",
            request="GET /api/entities/1/",
            output=f"\nGET /api/entities/1/ 200\nHeader: Value\n\n{to_json(ENTITY)}",
        ),
        CliCase(
            "api get --status-code entities/1",
            request="GET /api/entities/1/",
            output="200",
        ),
        CliCase(
            "api post --status-code entities",
            request="POST /api/entities/",
            output="201",
        ),
        CliCase(
            "api get --quiet entities/1", request="GET /api/entities/1/", output=""
        ),
        CliCase(
            "api get --json output.json entities/1",
            request="GET /api/entities/1/",
            saved={"output.json": ENTITY},
        ),
        # URL and API token
        CliCase(
            "api get -u https://other.test/path entities/1",
            request="GET https://other.test/path/api/entities/1/",
        ),
        CliCase(
            "api get -u 'https://other.test/path/?key=value' entities/1",
            request="GET https://other.test/path/api/entities/1/",
        ),
        CliCase(
            "api get entities/1",
            request="GET https://localhost/api/entities/1/",
            input="test\n",
            prompts="API token: \n",
            env={},
        ),
        CliCase(
            "api get -u invalid entities/1",
            request="GET https://other.test/api/entities/1/",
            input="https://other.test\n",
            prompts=f"{click.style('URL is invalid', fg='red')}\nURL: https://other.test\n",
        ),
        # Pagination
        CliCase(
            "api get --all-pages entities",
            request="GET /api/entities/",
            output=page(1, 200, 200)["results"],
            responses=[response(page(1, 100, 200)), response(page(101, 200, 200))],
        ),
        CliCase(
            "api get --all-pages entities",
            request="GET /api/entities/",
            output=page(1, 150, 150)["results"],
            responses=[response(page(1, 100, 150)), response(page(101, 150, 150))],
        ),
        CliCase(
            "api get --all-pages -p limit=50 entities",
            request="GET /api/entities/",
            output=page(1, 100, 100)["results"],
            responses=[response(page(1, 50, 100)), response(page(51, 100, 100))],
        ),
        # Errors
        CliCase("api notfound", output=None, exit_code=2),
        CliCase(
            "api post -b invalid entities",
            output=click.style("Invalid JSON format for body value", fg="red"),
            exit_code=1,
        ),
        CliCase(
            "api get entities",
            request="GET /api/entities/",
            output=click.style("Unauthorized: Invalid Rekono API token", fg="red"),
            exit_code=1,
            responses=[response(status=401)],
        ),
        CliCase(
            "api get entities",
            request="GET /api/entities/",
            output=click.style(
                "Unauthorized: User hasn't required permissions to perform this action",
                fg="red",
            ),
            exit_code=1,
            responses=[response(status=403)],
        ),
        CliCase(
            "api get entities",
            request="GET /api/entities/",
            output=click.style("404 Not Found", fg="red"),
            exit_code=1,
            responses=[response({"detail": "Not found."}, 404)],
        ),
        CliCase(
            "api post entities",
            request="POST /api/entities/",
            output=click.style("400 Bad Request - Invalid intensity", fg="red"),
            exit_code=1,
            responses=[
                response(
                    {
                        "non_field_errors": ["invalid intensity"],
                        "target": ["Target is disallowed"],
                    },
                    400,
                )
            ],
        ),
        CliCase(
            "api post entities",
            request="POST /api/entities/",
            output=click.style(
                "400 Bad Request - target: Target is disallowed", fg="red"
            ),
            exit_code=1,
            responses=[response({"target": ["Target is disallowed", "Other"]}, 400)],
        ),
        CliCase(
            "api post entities",
            request="POST /api/entities/",
            output=click.style("500 Internal Server Error", fg="red"),
            exit_code=1,
            responses=[response(status=500)],
        ),
        CliCase(
            "api get entities",
            request="GET /api/entities/",
            output=click.style("Rekono isn't reachable", fg="red"),
            exit_code=1,
            responses=[ConnectionError()],
        ),
        CliCase(
            "api get entities",
            request="GET /api/entities/",
            output=click.style(
                "TLS verification failed, use --no-verify to disable it", fg="red"
            ),
            exit_code=1,
            responses=[SSLError()],
        ),
        # Not retried to avoid duplicated entities
        CliCase(
            "api post entities",
            request="POST /api/entities/",
            output=click.style("Rekono isn't reachable", fg="red"),
            exit_code=1,
            responses=[ReadTimeout()],
        ),
    ]
