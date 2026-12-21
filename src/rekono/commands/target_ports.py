"""CLI command to manage TargetPort entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter, target_filter


class TargetPortsCommand(EntityCommand):
    """CLI command to manage TargetPort entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "delete",
    ]  # CLI commands
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all target ports or one if ID is provided",
        "create": "Create target port",
        "delete": "Delete target port",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-t", "--target", "target", required=True, type=int, help="Target ID"
        ),
        click.option(
            "-p", "--port", "port", required=True, type=int, help="Port number"
        ),
        click.option("--path", "path", type=str, help="Path to scan in the port"),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        click.option("--port", "port", type=int, help="Filter by port number"),
    ]


@click.group("target-ports", cls=TargetPortsCommand)
def target_ports():
    """Manage target ports."""
