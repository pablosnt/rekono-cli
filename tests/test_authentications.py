"""Test "authentications" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class AuthenticationsTest(RekonoCommandTest):
    """Test "authentications" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("authentications get 1", request="GET /api/authentications/1/"),
        CliCase(
            "authentications get", request="GET /api/authentications/", output=ENTITIES
        ),
        CliCase(
            "authentications get --project 1 --target 2 --target-port 3 --type Basic",
            request="GET /api/authentications/",
            data={"project": 1, "target": 2, "target_port": 3, "type": "Basic"},
            output=ENTITIES,
        ),
        CliCase(
            "authentications create --target-port 1 --name test --credential value",
            request="POST /api/authentications/",
            data={"target_port": 1, "name": "test", "secret": "value", "type": "Basic"},
        ),
        CliCase(
            "authentications create --target-port 1 --name test --type Token",
            request="POST /api/authentications/",
            data={"target_port": 1, "name": "test", "type": "Token", "secret": "value"},
            input="value\n",
            prompts="Credential: \n",
        ),
        CliCase(
            "authentications delete 1",
            request="DELETE /api/authentications/1/",
            output=[],
        ),
    ]
