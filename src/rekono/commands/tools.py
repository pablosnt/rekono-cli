"""CLI command to manage Tool entities."""

from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class ToolsCommand(EntityCommand):
    """CLI command to manage Tool entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all tools or one if ID is provided",
            [
                click.option(
                    "--installed/--not-installed",
                    "is_installed",
                    default=None,
                    help="Filter by tools that are installed or not",
                ),
            ],
        ),
    ]


@click.group("tools", cls=ToolsCommand)
def tools():
    """Get tools."""
