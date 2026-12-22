"""CLI command to manage VulnCheck settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class VulnCheckCommand(EntityCommand):
    """CLI command to manage VulnCheck settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--api-token",
                "api_token",
                type=str,
                prompt="VulnCheck API token",
                hide_input=True,
                help="VulnCheck API token",
            ),
        ]
    )


@click.group("vulncheck", cls=VulnCheckCommand)
def vulncheck():
    """Manage VulnCheck settings."""
