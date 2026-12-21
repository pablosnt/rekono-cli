"""CLI command to manage Credential entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.findings.base import TriageFindingsCommand
from rekono.framework.filters import host_filter, port_filter, technology_filter


class CredentialsCommand(TriageFindingsCommand):
    """CLI command to manage Credential entities."""

    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *TriageFindingsCommand.filter_options,
        host_filter,
        port_filter,
        technology_filter,
        click.option(
            "--email", "email__icontains", type=str, help="Filter by text in the email"
        ),
        click.option(
            "--username",
            "username__icontains",
            type=str,
            help="Filter by text in the username",
        ),
    ]


@click.group("credentials", cls=CredentialsCommand)
def credentials():
    """Manage credentials."""
