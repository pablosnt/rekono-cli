"""CLI command to manage VirusTotal settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand


class VirusTotalCommand(SettingsCommand):
    """CLI command to manage VirusTotal settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--api-token",
            "api_token",
            type=str,
            prompt="VirusTotal API token",
            hide_input=True,
            help="VirusTotal API token",
        ),
    ]


@click.group("virustotal", cls=VirusTotalCommand)
def virustotal():
    """Manage VirusTotal settings."""
