"""CLI command to manage Port entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import PortStatus, TransportProtocol
from rekono.commands.findings.base import FindingsCommand
from rekono.framework.filters import host_filter


class PortsCommand(FindingsCommand):
    """CLI command to manage Port entities."""

    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *FindingsCommand.filter_options,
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


@click.group("ports", cls=PortsCommand)
def ports():
    """Manage ports."""
