"""Test integrations CLI commands."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class IntegrationsTest(RekonoCommandTest):
    """Test "integrations" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations get nvdnist", request="GET /api/integrations/nvdnist/"),
        CliCase("integrations get", request="GET /api/integrations/", output=ENTITIES),
        CliCase(
            "integrations get --disabled",
            request="GET /api/integrations/",
            data={"enabled": False},
            output=ENTITIES,
        ),
        CliCase(
            "integrations update nvdnist --disabled",
            request="PUT /api/integrations/nvdnist/",
            data={"enabled": False},
        ),
        CliCase("integrations update nvdnist", output=None, exit_code=2),
    ]


class CvecrowdTest(RekonoCommandTest):
    """Test "integrations cvecrowd" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations cvecrowd get", request="GET /api/cvecrowd/1/"),
        CliCase(
            "integrations cvecrowd update --trending-days 7 --execute-per-execution",
            request="PUT /api/cvecrowd/1/",
            data={"trending_span_days": 7, "execute_per_execution": True},
        ),
        CliCase(
            "integrations cvecrowd update --api-token",
            request="PUT /api/cvecrowd/1/",
            data={"api_token": "secret"},
            input="secret\n",
            prompts="CVECrowd API token: \n",
        ),
    ]


class DefectdojoTest(RekonoCommandTest):
    """Test "integrations defectdojo" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase(
            "integrations defectdojo settings get",
            request="GET /api/defectdojo/settings/1/",
        ),
        CliCase(
            "integrations defectdojo settings update --server https://dojo.test --no-tls-validation --tag test --api-token",
            request="PUT /api/defectdojo/settings/1/",
            data={
                "server": "https://dojo.test",
                "tls_validation": False,
                "tag": "test",
                "api_token": "secret",
            },
            input="secret\n",
            prompts="DefectDojo API token: \n",
        ),
        CliCase(
            "integrations defectdojo sync --project 1",
            request="POST /api/defectdojo/sync/",
            data={"project": 1, "reimport": False, "close_old_findings": False},
        ),
        CliCase(
            "integrations defectdojo sync --project 1 --product 2 --engagement 3 --reimport --close-old-findings",
            request="POST /api/defectdojo/sync/",
            data={
                "project": 1,
                "product_id": 2,
                "engagement_id": 3,
                "reimport": True,
                "close_old_findings": True,
            },
        ),
        CliCase(
            "integrations defectdojo unsync 1",
            request="DELETE /api/defectdojo/sync/1/",
            output=[],
        ),
    ]


class NvdnistTest(RekonoCommandTest):
    """Test "integrations nvdnist" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations nvdnist get", request="GET /api/nvdnist/1/"),
        CliCase(
            "integrations nvdnist update",
            request="PUT /api/nvdnist/1/",
            data={"api_token": "secret"},
            input="secret\n",
            prompts="NvdNist API token: \n",
        ),
    ]


class SmtpTest(RekonoCommandTest):
    """Test "integrations smtp" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations smtp get", request="GET /api/smtp/1/"),
        CliCase(
            "integrations smtp update --host smtp.test --port 587 --username test --tls",
            request="PUT /api/smtp/1/",
            data={"host": "smtp.test", "port": 587, "username": "test", "tls": True},
        ),
        CliCase(
            "integrations smtp update --password",
            request="PUT /api/smtp/1/",
            data={"password": "secret"},
            input="secret\n",
            prompts="SMTP password: \n",
        ),
    ]


class TelegramTest(RekonoCommandTest):
    """Test "integrations telegram" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations telegram get", request="GET /api/telegram/settings/1/"),
        CliCase(
            "integrations telegram update",
            request="PUT /api/telegram/settings/1/",
            data={"token": "secret"},
            input="secret\n",
            prompts="Telegram bot token: \n",
        ),
    ]


class VirustotalTest(RekonoCommandTest):
    """Test "integrations virustotal" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations virustotal get", request="GET /api/virustotal/1/"),
        CliCase(
            "integrations virustotal update",
            request="PUT /api/virustotal/1/",
            data={"api_token": "secret"},
            input="secret\n",
            prompts="VirusTotal API token: \n",
        ),
    ]


class VulncheckTest(RekonoCommandTest):
    """Test "integrations vulncheck" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("integrations vulncheck get", request="GET /api/vulncheck/1/"),
        CliCase(
            "integrations vulncheck update",
            request="PUT /api/vulncheck/1/",
            data={"api_token": "secret"},
            input="secret\n",
            prompts="VulnCheck API token: \n",
        ),
    ]
