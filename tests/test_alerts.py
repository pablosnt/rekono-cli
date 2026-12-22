"""Test "alerts" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class AlertsTest(RekonoCommandTest):
    """Test "alerts" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("alerts get 1", request="GET /api/alerts/1/"),
        CliCase("alerts get", request="GET /api/alerts/", output=ENTITIES),
        CliCase(
            "alerts get --project 1 --item CVE --enabled",
            request="GET /api/alerts/",
            data={"project": 1, "item": "CVE", "enabled": True},
            output=ENTITIES,
        ),
        CliCase(
            "alerts create --project 1 --item Service --value ssh --subscribe-all",
            request="POST /api/alerts/",
            data={
                "project": 1,
                "item": "Service",
                "value": "ssh",
                "subscribe_all_members": True,
            },
        ),
        CliCase(
            "alerts update 1 --value http",
            request="PUT /api/alerts/1/",
            data={"value": "http"},
        ),
        CliCase("alerts delete 1", request="DELETE /api/alerts/1/", output=[]),
        CliCase("alerts enable 1", request="POST /api/alerts/1/enable/"),
        CliCase("alerts disable 1", request="DELETE /api/alerts/1/enable/", output=[]),
        CliCase("alerts subscribe 1", request="POST /api/alerts/1/subscription/"),
        CliCase(
            "alerts unsubscribe 1",
            request="DELETE /api/alerts/1/subscription/",
            output=[],
        ),
    ]
