"""CLI command to manage Target entities."""

from typing import ClassVar

import click

from rekono.client.enums import TargetType
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter


class TargetsCommand(EntityCommand):
    """CLI command to manage Target entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all targets or one if ID is provided",
            [
                project_filter,
                click.option(
                    "--type",
                    "type",
                    type=click.Choice([t.value for t in TargetType]),
                    help="Filter by target type",
                ),
            ],
        ),
        Subcommand.create(
            "Create target",
            [
                click.option(
                    "-p",
                    "--project",
                    "project",
                    required=True,
                    type=int,
                    help="Project ID",
                ),
                click.option(
                    "-t",
                    "--target",
                    "target",
                    required=True,
                    type=str,
                    help="Target address",
                ),
            ],
        ),
        Subcommand.delete("Delete target"),
    ]


@click.group("targets", cls=TargetsCommand)
def targets():
    """Manage targets."""
