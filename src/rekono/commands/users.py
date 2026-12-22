"""CLI command to manage User entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import UserRole
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter


class UsersCommand(EntityCommand):
    """CLI command to manage User entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "delete",
        "enable",
        "role",
        "invite",
        "resend",
    ]
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "delete": "delete_entity",
        "role": "put_entity",
        "invite": "post_entity",
    }
    actions_mapping: ClassVar[dict[str, str]] = {
        "enable": "enable",
        "resend": "resend",
    }
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all users or one if ID is provided",
        "delete": "Delete user",
        "enable": "Enable user",
        "role": "Update user role",
        "invite": "Invite new user",
        "resend": "Resend invitation to user",
    }
    write_options: ClassVar[list[Callable]] = [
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
    create_options: ClassVar[list[Callable]] = [
        click.option(
            "-e",
            "--email",
            "email",
            required=True,
            type=str,
            help="User email to send invitation",
        ),
    ]
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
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
    ]


@click.group("users", cls=UsersCommand)
def users():
    """Manage users."""
