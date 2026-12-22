"""CLI command to manage Step entities."""

from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import configuration_filter, process_filter, tool_filter


class StepsCommand(EntityCommand):
    """CLI command to manage Step entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all steps or one if ID is provided",
            [process_filter, configuration_filter, tool_filter],
        ),
        Subcommand.create(
            "Create step",
            [
                click.option(
                    "-p",
                    "--process",
                    "process_id",
                    required=True,
                    type=int,
                    help="Process ID",
                ),
                click.option(
                    "-c",
                    "--configuration",
                    "configuration_id",
                    required=True,
                    type=int,
                    help="Configuration ID",
                ),
            ],
        ),
        Subcommand.delete("Delete step"),
    ]


@click.group("steps", cls=StepsCommand)
def steps():
    """Manage steps."""
