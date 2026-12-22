"""CLI command to manage Technology entities."""

from typing import ClassVar

import click

from rekono.commands.findings.base import findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import host_filter, port_filter


class TechnologiesCommand(EntityCommand):
    """CLI command to manage Technology entities."""

    subcommands: ClassVar[list[Subcommand]] = findings_subcommands(
        [
            host_filter,
            port_filter,
            click.option(
                "--name", "name__icontains", type=str, help="Filter by text in the name"
            ),
            click.option(
                "--version",
                "version__icontains",
                type=str,
                help="Filter by text in the version",
            ),
        ]
    )


@click.group("technologies", cls=TechnologiesCommand)
def technologies():
    """Manage technologies."""
