"""Framework for unit testing of Rekono CLI."""

import json
import os
import shlex
from collections.abc import Sequence
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any, ClassVar, NamedTuple
from unittest import TestCase, mock

from click.testing import CliRunner
from requests.models import Response

from rekono.main import rekono
from tests.mock import ENTITY, URL, api, to_json


class CliCase(NamedTuple):
    command: str
    input: str | None = None  # Values typed by the user, one per line
    env: dict[str, str | None] = {  # noqa: RUF012
        "REKONO_URL": URL,
        "REKONO_TOKEN": "test",
    }
    request: str | None = None  # Like "GET /api/tools/"
    data: dict[str, Any] | None = None  # Expected filters or body
    responses: Sequence[Response | Exception] = ()  # One per expected request
    prompts: str = ""  # Expected terminal text while asking the user, before the output
    output: Any = ENTITY  # None to skip the output check
    saved: dict[str, Any] = {}  # noqa: RUF012
    exit_code: int = 0

    @property
    def expected_data(self) -> dict[str, Any] | None:
        if self.data and self.request and self.request.startswith("GET"):
            # Query parameters are always sent as text
            return {k: str(v) for k, v in self.data.items()}
        return self.data

    def run(self, test: TestCase) -> None:
        """Test Rekono CLI command."""
        with mock.patch(
            "requests.Session.request", side_effect=self.responses or api
        ) as request:
            result = CliRunner().invoke(
                rekono, shlex.split(self.command), input=self.input, env=self.env
            )
        if self.output is not None:
            output = (
                self.output if isinstance(self.output, str) else to_json(self.output)
            )
            test.assertEqual(
                self.prompts + (f"{output}\n" if output else ""), result.output
            )
        test.assertEqual(self.exit_code, result.exit_code)
        saved = {}
        for path in Path().iterdir():
            saved[path.name] = path.read_text()
            path.unlink()
        test.assertEqual({k: to_json(v) for k, v in self.saved.items()}, saved)
        test.assertEqual(
            (len(self.responses) or 1) if self.request else 0, request.call_count
        )
        for call in request.call_args_list:
            method, url = call.args
            body, params = call.kwargs["data"], call.kwargs["params"] or {}
            filters = {k: v for k, v in params.items() if k not in ("page", "limit")}
            # Bodies are sent as JSON, except when uploading files
            data = (
                json.loads(body) if isinstance(body, str) else body or filters or None
            )
            test.assertEqual(self.request, f"{method} {url.removeprefix(URL)}")
            test.assertEqual(self.expected_data, data)


class RekonoCommandTest(TestCase):
    """Framework for unit testing of Rekono CLI."""

    unit_tests: ClassVar[list[CliCase]] = []

    def setUp(self) -> None:
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(directory.name)

    def test_rekono_cli(self) -> None:
        """Execute configured unit tests."""
        for case in self.unit_tests:
            with self.subTest(case.command):
                case.run(self)
