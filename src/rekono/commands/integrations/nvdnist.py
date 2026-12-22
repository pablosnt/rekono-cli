"""CLI command to manage NVD NIST settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class NvdNistCommand(EntityCommand):
    """CLI command to manage NVD NIST settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--api-token",
                "api_token",
                type=str,
                prompt="NvdNist API token",
                hide_input=True,
                help="NvdNist API token",
            ),
        ]
    )


@click.group("nvdnist", cls=NvdNistCommand)
def nvdnist():
    """Manage NVD NIST settings."""
