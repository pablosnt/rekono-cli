"""CLI command to manage HttpHeader entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter, target_filter, user_filter

write_options: list[Callable] = [
    click.option("-k", "--key", "key", type=str, required=True, help="Header name"),
    click.option(
        "-v", "--value", "value", type=str, required=True, help="Header value"
    ),
]


class HttpHeadersCommand(EntityCommand):
    """CLI command to manage HttpHeader entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all HTTP headers or one if ID is provided",
            [project_filter, target_filter, user_filter],
        ),
        Subcommand.create(
            "Create HTTP header",
            [
                *write_options,
                click.option(
                    "-t",
                    "--target",
                    "target",
                    type=int,
                    help="Target ID to send the header to",
                ),
                click.option(
                    "--user",
                    "user",
                    type=int,
                    help="User ID whose executions send the header",
                ),
            ],
        ),
        Subcommand.update("Update HTTP header", write_options),
        Subcommand.delete("Delete HTTP header"),
    ]


@click.group("http-headers", cls=HttpHeadersCommand)
def http_headers():
    """Manage HTTP headers sent by the tools."""
