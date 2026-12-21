"""CLI command to manage Telegram bot settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand


class TelegramCommand(SettingsCommand):
    """CLI command to manage Telegram bot settings."""

    endpoint = "/api/telegram/settings/"
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--token",
            "token",
            type=str,
            prompt="Telegram bot token",
            hide_input=True,
            help="Telegram bot token",
        ),
    ]


@click.group("telegram", cls=TelegramCommand)
def telegram():
    """Manage Telegram bot settings."""
