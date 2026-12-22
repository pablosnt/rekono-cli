"""Test "http-headers" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class HttpHeadersTest(RekonoCommandTest):
    """Test "http-headers" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("http-headers get 1", request="GET /api/http-headers/1/"),
        CliCase("http-headers get", request="GET /api/http-headers/", output=ENTITIES),
        CliCase(
            "http-headers get --project 1 --target 2 --user 3",
            request="GET /api/http-headers/",
            data={"project": 1, "target": 2, "user": 3},
            output=ENTITIES,
        ),
        CliCase(
            "http-headers create --key X-Test --value value --target 1",
            request="POST /api/http-headers/",
            data={"key": "X-Test", "value": "value", "target": 1},
        ),
        CliCase(
            "http-headers create --key X-Test --value value --user 1",
            request="POST /api/http-headers/",
            data={"key": "X-Test", "value": "value", "user": 1},
        ),
        CliCase(
            "http-headers update 1 --key X-Test --value value",
            request="PUT /api/http-headers/1/",
            data={"key": "X-Test", "value": "value"},
        ),
        CliCase(
            "http-headers delete 1", request="DELETE /api/http-headers/1/", output=[]
        ),
    ]
