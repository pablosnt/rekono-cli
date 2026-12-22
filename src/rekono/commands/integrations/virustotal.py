"""CLI command to manage VirusTotal settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class VirusTotalCommand(EntityCommand):
    """CLI command to manage VirusTotal settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--api-token",
                "api_token",
                type=str,
                prompt="VirusTotal API token",
                hide_input=True,
                help="VirusTotal API token",
            ),
        ]
    )


@click.group("virustotal", cls=VirusTotalCommand)
def virustotal():
    """Manage VirusTotal settings."""
