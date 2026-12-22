"""Test "input-technologies" and "input-vulnerabilities" CLI commands."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class InputTechnologiesTest(RekonoCommandTest):
    """Test "input-technologies" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase(
            "input-technologies get 1", request="GET /api/parameters/technologies/1/"
        ),
        CliCase(
            "input-technologies get",
            request="GET /api/parameters/technologies/",
            output=ENTITIES,
        ),
        CliCase(
            "input-technologies get --project 1 --target 2",
            request="GET /api/parameters/technologies/",
            data={"project": 1, "target": 2},
            output=ENTITIES,
        ),
        CliCase(
            "input-technologies create --name WordPress --version 6.0",
            request="POST /api/parameters/technologies/",
            data={"name": "WordPress", "version": "6.0"},
        ),
    ]


class InputVulnerabilitiesTest(RekonoCommandTest):
    """Test "input-vulnerabilities" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase(
            "input-vulnerabilities get 1",
            request="GET /api/parameters/vulnerabilities/1/",
        ),
        CliCase(
            "input-vulnerabilities get",
            request="GET /api/parameters/vulnerabilities/",
            output=ENTITIES,
        ),
        CliCase(
            "input-vulnerabilities get --project 1 --target 2",
            request="GET /api/parameters/vulnerabilities/",
            data={"project": 1, "target": 2},
            output=ENTITIES,
        ),
        CliCase(
            "input-vulnerabilities create --cve CVE-2021-44228",
            request="POST /api/parameters/vulnerabilities/",
            data={"cve": "CVE-2021-44228"},
        ),
    ]
