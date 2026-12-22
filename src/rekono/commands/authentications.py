"""CLI command to manage Authentication entities."""

from typing import ClassVar

import click

from rekono.client.enums import AuthenticationType
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter, target_filter, target_port_filter


class AuthenticationsCommand(EntityCommand):
    """CLI command to manage Authentication entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all authentications or one if ID is provided",
            [
                project_filter,
                target_filter,
                target_port_filter,
                click.option(
                    "--type",
                    "type",
                    type=click.Choice([t.value for t in AuthenticationType]),
                    help="Filter by authentication type",
                ),
            ],
        ),
        Subcommand.create(
            "Create authentication",
            [
                click.option(
                    "-p",
                    "--target-port",
                    "target_port",
                    required=True,
                    type=int,
                    help="Related target port ID",
                ),
                click.option(
                    "-n",
                    "--name",
                    "name",
                    required=True,
                    type=str,
                    help="Authentication name",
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
            ],
        ),
        Subcommand.delete("Delete authentication"),
    ]


@click.group("authentications", cls=AuthenticationsCommand)
def authentications():
    """Manage target authentications."""
