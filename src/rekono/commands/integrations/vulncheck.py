"""CLI command to manage VulnCheck settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand


class VulnCheckCommand(SettingsCommand):
    """CLI command to manage VulnCheck settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--api-token",
            "api_token",
            type=str,
            prompt="VulnCheck API token",
            hide_input=True,
            help="VulnCheck API token",
        ),
    ]


@click.group("vulncheck", cls=VulnCheckCommand)
def vulncheck():
    """Manage VulnCheck settings."""
