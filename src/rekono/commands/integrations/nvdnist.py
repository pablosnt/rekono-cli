"""CLI command to manage NVD NIST settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand


class NvdNistCommand(SettingsCommand):
    """CLI command to manage NVD NIST settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--api-token",
            "api_token",
            type=str,
            prompt="NvdNist API token",
            hide_input=True,
            help="NvdNist API token",
        ),
    ]


@click.group("nvdnist", cls=NvdNistCommand)
def nvdnist():
    """Manage NVD NIST settings."""
