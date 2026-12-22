"""Test "settings" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest


class SettingsTest(RekonoCommandTest):
    """Test "settings" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("settings get", request="GET /api/settings/1/"),
        CliCase(
            "settings update --max-file-size 512 --all-proxy a --http-proxy '' --https-proxy b --ftp-proxy c --no-proxy d --auto-fix",
            request="PUT /api/settings/1/",
            data={
                "max_uploaded_file_mb": 512,
                "all_proxy": "a",
                "http_proxy": "",
                "https_proxy": "b",
                "ftp_proxy": "c",
                "no_proxy": "d",
                "auto_fix_findings": True,
            },
        ),
    ]


class MonitorTest(RekonoCommandTest):
    """Test "monitor" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("monitor get", request="GET /api/monitor/1/"),
        CliCase(
            "monitor update --hour-span 48",
            request="PUT /api/monitor/1/",
            data={"hour_span": 48},
        ),
    ]
