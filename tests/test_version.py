"""Test "version" CLI command and "--version" option."""

from typing import ClassVar

import click
from requests.exceptions import ConnectionError, SSLError

from rekono import VERSION
from tests.framework import CliCase, RekonoCommandTest
from tests.mock import response


class VersionTest(RekonoCommandTest):
    """Test "version" CLI command and "--version" option."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("--version", output=VERSION),
        CliCase(
            "version",
            request="GET /api/schema/",
            output=f"CLI: {VERSION}\nRekono: 2.0.0",
            responses=[response({"info": {"version": "2.0.0"}})],
        ),
        # Unexpected response
        CliCase(
            "version",
            request="GET /api/schema/",
            output=f"CLI: {VERSION}\n"
            + click.style("Rekono version isn't available", fg="red"),
            exit_code=1,
        ),
        # Server not reachable
        CliCase(
            "version",
            request="GET /api/schema/",
            output=f"CLI: {VERSION}\n"
            + click.style("Rekono isn't reachable", fg="red"),
            exit_code=1,
            responses=[ConnectionError()],
        ),
        CliCase(
            "version",
            request="GET /api/schema/",
            output=f"CLI: {VERSION}\n{click.style('TLS verification failed, use --no-verify to disable it', fg='red')}",
            exit_code=1,
            responses=[SSLError()],
        ),
    ]
