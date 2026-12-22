"""CLI command to manage Configuration entities."""

from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import process_filter, tool_filter


class ConfigurationsCommand(EntityCommand):
    """CLI command to manage Configuration entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all configurations or one if ID is provided",
            [tool_filter, process_filter],
        )
    ]


@click.group("configurations", cls=ConfigurationsCommand)
def configurations():
    """Get configurations."""
