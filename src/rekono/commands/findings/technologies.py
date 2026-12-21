"""CLI command to manage Technology entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.findings.base import FindingsCommand
from rekono.framework.filters import host_filter, port_filter


class TechnologiesCommand(FindingsCommand):
    """CLI command to manage Technology entities."""

    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *FindingsCommand.filter_options,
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


@click.group("technologies", cls=TechnologiesCommand)
def technologies():
    """Manage technologies."""
