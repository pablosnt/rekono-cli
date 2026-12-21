"""CLI command to manage user profile."""

import json
from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import NotificationScope
from rekono.framework.commands.entity import EntityCommand


class ProfileCommand(EntityCommand):
    """CLI command to manage user profile."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "update",
        "telegram",
    ]  # CLI commands
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_single_entity",
        "update": "put_single_entity",
        "telegram": "link_telegram_bot",
    }
    single_id = None  # Profile endpoint doesn't need Id
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get current user profile",
        "update": "Update current user profile",
        "telegram": "Link Telegram bot to current user",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-e", "--email", "email", required=True, type=str, help="User email"
        ),
        click.option("--first-name", "first_name", type=str, help="User first name"),
        click.option("--last-name", "last_name", type=str, help="User last name"),
        click.option(
            "--notification-scope",
            "notification_scope",
            type=click.Choice([t.value for t in NotificationScope]),
            help="Executions and findings to be notified about",
        ),
        click.option(
            "--email-notifications/--no-email-notifications",
            "email_notifications",
            default=None,
            help="Receive notifications via email",
        ),
        click.option(
            "--telegram-notifications/--no-telegram-notifications",
            "telegram_notifications",
            default=None,
            help="Receive notifications via Telegram",
        ),
    ]

    @staticmethod
    @click.command
    @click.pass_context
    @click.option(
        "--token",
        "token",
        type=str,
        prompt="Telegram token",
        hide_input=True,
        help="Token provided by Telegram bot",
    )
    def link_telegram_bot(
        ctx: click.Context,
        token: str,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ) -> None:
        """Link user account to Telegram chat.

        Args:
            ctx (click.Context): Click context.
            token (str): Temporal token provided by Rekono bot.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
        """
        ctx.invoke(
            ProfileCommand.post,
            endpoint="/api/telegram/link/",
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=json.dumps({"otp": token}),
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
            json_output=None,
        )


@click.group("profile", cls=ProfileCommand)
def profile():
    """Manage user profile."""
