"""CLI command to manage Alert entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import AlertItem
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter


class AlertsCommand(EntityCommand):
    """CLI command to manage Alert entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "update",
        "delete",
        "enable",
        "disable",
        "subscribe",
        "unsubscribe",
    ]  # CLI commands
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "create": "post_entity",
        "update": "put_entity",
        "delete": "delete_entity",
        "disable": "delete_entity",
        "unsubscribe": "delete_entity",
    }
    actions_mapping: ClassVar[dict[str, str]] = {
        "enable": "enable",
        "disable": "enable",
        "subscribe": "subscription",
        "unsubscribe": "subscription",
    }
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all alerts or one if ID is provided",
        "create": "Create alert",
        "update": "Update alert",
        "delete": "Delete alert",
        "enable": "Enable alert",
        "disable": "Disable alert",
        "subscribe": "Subscribe current user to alert",
        "unsubscribe": "Unsubscribe current user from alert",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-v", "--value", "value", type=str, help="Value that triggers the alert"
        ),
    ]
    # Specific options for post only
    create_options: ClassVar[list[Callable]] = [
        click.option(
            "-p", "--project", "project", type=int, required=True, help="Project ID"
        ),
        click.option(
            "-i",
            "--item",
            "item",
            type=click.Choice([t.value for t in AlertItem]),
            required=True,
            help="Item that triggers the alert",
        ),
        click.option(
            "--subscribe-all",
            "subscribe_all_members",
            is_flag=True,
            default=False,
            help="Subscribe all project members",
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        click.option(
            "--item",
            "item",
            type=click.Choice([t.value for t in AlertItem]),
            help="Filter by item",
        ),
        click.option(
            "--enabled/--disabled",
            "enabled",
            default=None,
            help="Filter by alerts that are enabled or not",
        ),
    ]


@click.group("alerts", cls=AlertsCommand)
def alerts():
    """Manage alerts."""
