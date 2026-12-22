"""CLI command to manage HttpHeader entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter, target_filter, user_filter


class HttpHeadersCommand(EntityCommand):
    """CLI command to manage HttpHeader entities."""

    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all HTTP headers or one if ID is provided",
        "create": "Create HTTP header",
        "update": "Update HTTP header",
        "delete": "Delete HTTP header",
    }
    write_options: ClassVar[list[Callable]] = [
        click.option("-k", "--key", "key", type=str, required=True, help="Header name"),
        click.option(
            "-v", "--value", "value", type=str, required=True, help="Header value"
        ),
    ]
    create_options: ClassVar[list[Callable]] = [
        click.option(
            "-t", "--target", "target", type=int, help="Target ID to send the header to"
        ),
        click.option(
            "--user", "user", type=int, help="User ID whose executions send the header"
        ),
    ]
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        user_filter,
    ]


@click.group("http-headers", cls=HttpHeadersCommand)
def http_headers():
    """Manage HTTP headers sent by the tools."""
