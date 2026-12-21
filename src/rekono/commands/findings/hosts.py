"""CLI command to manage Host entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import HostOS
from rekono.commands.findings.base import FindingsCommand


class HostsCommand(FindingsCommand):
    """CLI command to manage Host entities."""

    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *FindingsCommand.filter_options,
        click.option(
            "--ip", "ip__icontains", type=str, help="Filter by text in the IP"
        ),
        click.option(
            "--domain",
            "domain__icontains",
            type=str,
            help="Filter by text in the domain",
        ),
        click.option(
            "--os",
            "os__icontains",
            type=str,
            help="Filter by text in the operating system",
        ),
        click.option(
            "--os-type",
            "os_type",
            type=click.Choice([t.value for t in HostOS]),
            help="Filter by operating system type",
        ),
        click.option(
            "--country",
            "country__icontains",
            type=str,
            help="Filter by text in the country",
        ),
        click.option(
            "--city", "city__icontains", type=str, help="Filter by text in the city"
        ),
    ]


@click.group("hosts", cls=HostsCommand)
def hosts():
    """Manage hosts."""
