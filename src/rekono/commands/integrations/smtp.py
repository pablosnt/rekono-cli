"""CLI command to manage SMTP settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class SmtpCommand(EntityCommand):
    """CLI command to manage SMTP settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option("--host", "host", type=str, help="SMTP server"),
            click.option(
                "--port", "port", type=click.IntRange(0, 65535), help="SMTP port"
            ),
            click.option("--username", "username", type=str, help="SMTP username"),
            click.option(
                "--password",
                "password",
                type=str,
                prompt="SMTP password",
                prompt_required=False,
                hide_input=True,
                help="SMTP password. Use it without value to be prompted",
            ),
            click.option("--tls/--no-tls", "tls", default=None, help="Use TLS"),
        ]
    )


@click.group("smtp", cls=SmtpCommand)
def smtp():
    """Manage SMTP settings."""
