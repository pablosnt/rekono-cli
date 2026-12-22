"""CLI command to manage Alert entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import AlertItem
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter

write_options: list[Callable] = [
    click.option(
        "-v", "--value", "value", type=str, help="Value that triggers the alert"
    ),
]


class AlertsCommand(EntityCommand):
    """CLI command to manage Alert entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all alerts or one if ID is provided",
            [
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
            ],
        ),
        Subcommand.create(
            "Create alert",
            [
                *write_options,
                click.option(
                    "-p",
                    "--project",
                    "project",
                    type=int,
                    required=True,
                    help="Project ID",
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
            ],
        ),
        Subcommand.update("Update alert", write_options),
        Subcommand.delete("Delete alert"),
        Subcommand("enable", "post_entity", "Enable alert", action="enable"),
        Subcommand("disable", "delete_entity", "Disable alert", action="enable"),
        Subcommand(
            "subscribe",
            "post_entity",
            "Subscribe current user to alert",
            action="subscription",
        ),
        Subcommand(
            "unsubscribe",
            "delete_entity",
            "Unsubscribe current user from alert",
            action="subscription",
        ),
    ]


@click.group("alerts", cls=AlertsCommand)
def alerts():
    """Manage alerts."""
