"""CLI command to manage Process entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import configuration_filter, tag_filter, tool_filter
from rekono.framework.options import tags_option


class ProcessesCommand(EntityCommand):
    """CLI command to manage Process entities."""

    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all processes or one if ID is provided",
        "create": "Create process",
        "update": "Update process",
        "delete": "Delete process",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-n", "--name", "name", required=True, type=str, help="Process name"
        ),
        click.option(
            "-d",
            "--description",
            "description",
            required=True,
            type=str,
            help="Process description",
        ),
        tags_option,
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        configuration_filter,
        tool_filter,
        tag_filter,
    ]


@click.group("processes", cls=ProcessesCommand)
def processes():
    """Manage processes."""
