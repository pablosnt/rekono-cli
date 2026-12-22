"""CLI command to manage Telegram bot settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class TelegramCommand(EntityCommand):
    """CLI command to manage Telegram bot settings."""

    endpoint = "/api/telegram/settings/"
    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--token",
                "token",
                type=str,
                prompt="Telegram bot token",
                hide_input=True,
                help="Telegram bot token",
            ),
        ]
    )


@click.group("telegram", cls=TelegramCommand)
def telegram():
    """Manage Telegram bot settings."""
