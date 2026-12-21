"""CLI command to manage SMTP settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand


class SmtpCommand(SettingsCommand):
    """CLI command to manage SMTP settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option("--host", "host", type=str, help="SMTP server"),
        click.option("--port", "port", type=click.IntRange(0, 65535), help="SMTP port"),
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


@click.group("smtp", cls=SmtpCommand)
def smtp():
    """Manage SMTP settings."""
