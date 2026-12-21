"""CLI command to manage Configuration entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import process_filter, tool_filter


class ConfigurationsCommand(EntityCommand):
    """CLI command to manage Configuration entities."""

    supported_commands: ClassVar[list[str]] = ["get"]  # CLI commands
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all configurations or one if ID is provided",
    }
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        tool_filter,
        process_filter,
    ]


@click.group("configurations", cls=ConfigurationsCommand)
def configurations():
    """Get configurations."""
