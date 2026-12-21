"""CLI command to manage Tool entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand


class ToolsCommand(EntityCommand):
    """CLI command to manage Tool entities."""

    supported_commands: ClassVar[list[str]] = ["get"]  # CLI commands
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all tools or one if ID is provided",
    }
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        click.option(
            "--installed/--not-installed",
            "is_installed",
            default=None,
            help="Filter by tools that are installed or not",
        ),
    ]


@click.group("tools", cls=ToolsCommand)
def tools():
    """Get tools."""
