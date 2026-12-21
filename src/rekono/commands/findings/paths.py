"""CLI command to manage Path entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import PathType
from rekono.commands.findings.base import FindingsCommand
from rekono.framework.filters import host_filter, port_filter


class PathsCommand(FindingsCommand):
    """CLI command to manage Path entities."""

    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *FindingsCommand.filter_options,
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
        click.option("--status", "status", type=int, help="Filter by HTTP status code"),
    ]


@click.group("paths", cls=PathsCommand)
def paths():
    """Manage paths."""
