"""CLI command to manage Port entities."""

from typing import ClassVar

import click

from rekono.client.enums import PortStatus, TransportProtocol
from rekono.commands.findings.base import findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import host_filter


class PortsCommand(EntityCommand):
    """CLI command to manage Port entities."""

    subcommands: ClassVar[list[Subcommand]] = findings_subcommands(
        [
            host_filter,
            click.option("--port", "port", type=int, help="Filter by port number"),
            click.option(
                "--protocol",
                "protocol__iexact",
                type=click.Choice([t.value for t in TransportProtocol]),
                help="Filter by protocol",
            ),
            click.option(
                "--service",
                "service__icontains",
                type=str,
                help="Filter by text in the service",
            ),
            click.option(
                "--status",
                "status",
                type=click.Choice([t.value for t in PortStatus]),
                help="Filter by port status",
            ),
        ]
    )


@click.group("ports", cls=PortsCommand)
def ports():
    """Manage ports."""
