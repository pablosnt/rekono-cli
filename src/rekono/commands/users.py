"""CLI command to manage User entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import UserRole
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter

role_options: list[Callable] = [
    click.option(
        "-r",
        "--role",
        "role",
        required=False,
        default=UserRole.READER.value,
        type=click.Choice([t.value for t in UserRole]),
        help="User role",
    ),
]


class UsersCommand(EntityCommand):
    """CLI command to manage User entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all users or one if ID is provided",
            [
                project_filter,
                click.option(
                    "--role",
                    "role",
                    type=click.Choice([t.value for t in UserRole]),
                    help="Filter by role",
                ),
                click.option(
                    "--active/--not-active",
                    "is_active",
                    default=None,
                    help="Filter by users that are active or not",
                ),
            ],
        ),
        Subcommand.delete("Delete user"),
        Subcommand("enable", "post_entity", "Enable user", action="enable"),
        Subcommand("role", "put_entity", "Update user role", options=role_options),
        Subcommand(
            "invite",
            "post_entity",
            "Invite new user",
            options=[
                *role_options,
                click.option(
                    "-e",
                    "--email",
                    "email",
                    required=True,
                    type=str,
                    help="User email to send invitation",
                ),
            ],
        ),
        Subcommand(
            "resend", "post_entity", "Resend invitation to user", action="resend"
        ),
    ]


@click.group("users", cls=UsersCommand)
def users():
    """Manage users."""
