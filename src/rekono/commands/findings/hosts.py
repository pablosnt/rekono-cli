"""CLI command to manage Host entities."""

from typing import ClassVar

import click

from rekono.client.enums import HostOS
from rekono.commands.findings.base import findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class HostsCommand(EntityCommand):
    """CLI command to manage Host entities."""

    subcommands: ClassVar[list[Subcommand]] = findings_subcommands(
        [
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
    )


@click.group("hosts", cls=HostsCommand)
def hosts():
    """Manage hosts."""
