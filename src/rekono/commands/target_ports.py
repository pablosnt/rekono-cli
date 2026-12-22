"""CLI command to manage TargetPort entities."""

from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter, target_filter


class TargetPortsCommand(EntityCommand):
    """CLI command to manage TargetPort entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all target ports or one if ID is provided",
            [
                project_filter,
                target_filter,
                click.option("--port", "port", type=int, help="Filter by port number"),
            ],
        ),
        Subcommand.create(
            "Create target port",
            [
                click.option(
                    "-t",
                    "--target",
                    "target",
                    required=True,
                    type=int,
                    help="Target ID",
                ),
                click.option(
                    "-p", "--port", "port", required=True, type=int, help="Port number"
                ),
                click.option(
                    "--path", "path", type=str, help="Path to scan in the port"
                ),
            ],
        ),
        Subcommand.delete("Delete target port"),
    ]


@click.group("target-ports", cls=TargetPortsCommand)
def target_ports():
    """Manage target ports."""
