"""CLI command to manage Target entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import TargetType
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter


class TargetsCommand(EntityCommand):
    """CLI command to manage Target entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "delete",
    ]  # CLI commands
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all targets or one if ID is provided",
        "create": "Create target",
        "delete": "Delete target",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-p", "--project", "project", required=True, type=int, help="Project ID"
        ),
        click.option(
            "-t", "--target", "target", required=True, type=str, help="Target address"
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        click.option(
            "--type",
            "type",
            type=click.Choice([t.value for t in TargetType]),
            help="Filter by target type",
        ),
    ]


@click.group("targets", cls=TargetsCommand)
def targets():
    """Manage targets."""
