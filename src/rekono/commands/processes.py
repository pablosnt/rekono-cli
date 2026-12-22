"""CLI command to manage Process entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import configuration_filter, tag_filter, tool_filter
from rekono.framework.options import replace_tags_option, tags_option

write_options: list[Callable] = [
    click.option("-n", "--name", "name", required=True, type=str, help="Process name"),
    click.option(
        "-d",
        "--description",
        "description",
        required=True,
        type=str,
        help="Process description",
    ),
]


class ProcessesCommand(EntityCommand):
    """CLI command to manage Process entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all processes or one if ID is provided",
            [configuration_filter, tool_filter, tag_filter],
        ),
        Subcommand.create("Create process", [*write_options, tags_option]),
        Subcommand.update("Update process", [*write_options, replace_tags_option]),
        Subcommand.delete("Delete process"),
    ]


@click.group("processes", cls=ProcessesCommand)
def processes():
    """Manage processes."""
