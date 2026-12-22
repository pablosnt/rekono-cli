"""CLI command to manage TargetDenylist entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand

write_options: list[Callable] = [
    click.option(
        "-t",
        "--target",
        "target",
        type=str,
        required=True,
        help="Target or regular expression to deny",
    ),
]


class TargetDenylistCommand(EntityCommand):
    """CLI command to manage TargetDenylist entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get("Get all denied targets or one if ID is provided"),
        Subcommand.create("Add target to the denylist", write_options),
        Subcommand.update("Update denied target", write_options),
        Subcommand.delete("Remove target from the denylist"),
    ]


@click.group("target-denylist", cls=TargetDenylistCommand)
def target_denylist():
    """Manage targets that can't be scanned."""
