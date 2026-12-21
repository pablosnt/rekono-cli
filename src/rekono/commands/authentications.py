"""CLI command to manage Authentication entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import AuthenticationType
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter, target_filter, target_port_filter


class AuthenticationsCommand(EntityCommand):
    """CLI command to manage Authentication entities."""

    # CLI commands
    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "delete",
    ]
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all authentications or one if ID is provided",
        "create": "Create authentication",
        "delete": "Delete authentication",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-p",
            "--target-port",
            "target_port",
            required=True,
            type=int,
            help="Related target port ID",
        ),
        click.option(
            "-n", "--name", "name", required=True, type=str, help="Authentication name"
        ),
        click.option(
            "--credential",
            "secret",
            type=str,
            prompt="Credential",
            hide_input=True,
            help="Credential value",
        ),
        click.option(
            "-t",
            "--type",
            "type",
            required=False,
            default=AuthenticationType.BASIC.value,
            type=click.Choice([t.value for t in AuthenticationType]),
            help="Authentication type",
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        target_port_filter,
        click.option(
            "--type",
            "type",
            type=click.Choice([t.value for t in AuthenticationType]),
            help="Filter by authentication type",
        ),
    ]


@click.group("authentications", cls=AuthenticationsCommand)
def authentications():
    """Manage target authentications."""
