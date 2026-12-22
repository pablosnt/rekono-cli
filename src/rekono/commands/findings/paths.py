"""CLI command to manage Path entities."""

from typing import ClassVar

import click

from rekono.client.enums import PathType
from rekono.commands.findings.base import findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import host_filter, port_filter


class PathsCommand(EntityCommand):
    """CLI command to manage Path entities."""

    subcommands: ClassVar[list[Subcommand]] = findings_subcommands(
        [
            host_filter,
            port_filter,
            click.option(
                "--path", "path__icontains", type=str, help="Filter by text in the path"
            ),
            click.option(
                "--type",
                "type",
                type=click.Choice([t.value for t in PathType]),
                help="Filter by path type",
            ),
            click.option(
                "--status", "status", type=int, help="Filter by HTTP status code"
            ),
        ]
    )


@click.group("paths", cls=PathsCommand)
def paths():
    """Manage paths."""
