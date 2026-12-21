"""CLI command to manage Step entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import configuration_filter, process_filter, tool_filter


class StepsCommand(EntityCommand):
    """CLI command to manage Step entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "delete",
    ]  # CLI commands
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all steps or one if ID is provided",
        "create": "Create step",
        "delete": "Delete step",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-p", "--process", "process_id", required=True, type=int, help="Process ID"
        ),
        click.option(
            "-c",
            "--configuration",
            "configuration_id",
            required=True,
            type=int,
            help="Configuration ID",
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        process_filter,
        configuration_filter,
        tool_filter,
    ]


@click.group("steps", cls=StepsCommand)
def steps():
    """Manage steps."""
