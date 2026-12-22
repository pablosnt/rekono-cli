"""CLI command to manage Credential entities."""

from typing import ClassVar

import click

from rekono.commands.findings.base import triage_findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import host_filter, port_filter, technology_filter


class CredentialsCommand(EntityCommand):
    """CLI command to manage Credential entities."""

    subcommands: ClassVar[list[Subcommand]] = triage_findings_subcommands(
        [
            host_filter,
            port_filter,
            technology_filter,
            click.option(
                "--email",
                "email__icontains",
                type=str,
                help="Filter by text in the email",
            ),
            click.option(
                "--username",
                "username__icontains",
                type=str,
                help="Filter by text in the username",
            ),
        ]
    )


@click.group("credentials", cls=CredentialsCommand)
def credentials():
    """Manage credentials."""
