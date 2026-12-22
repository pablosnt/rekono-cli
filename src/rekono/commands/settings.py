"""CLI commands to manage system and monitor settings."""

from collections.abc import Callable, Sequence
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


def settings_subcommands(options: Sequence[Callable]) -> list[Subcommand]:
    """Get the subcommands to manage any settings.

    Args:
        options: Options with the settings that can be updated.

    Returns:
        The subcommands to get and update the settings.
    """
    return [
        Subcommand("get", "get_single_entity", "Get settings"),
        Subcommand("update", "put_single_entity", "Update settings", options=options),
    ]


class SystemSettingsCommand(EntityCommand):
    """CLI command to manage system settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--max-file-size",
                "max_uploaded_file_mb",
                type=int,
                help="Maximum size in MB of the uploaded files",
            ),
            click.option(
                "--all-proxy", "all_proxy", type=str, help="Proxy for all requests"
            ),
            click.option("--http-proxy", "http_proxy", type=str, help="HTTP proxy"),
            click.option("--https-proxy", "https_proxy", type=str, help="HTTPS proxy"),
            click.option("--ftp-proxy", "ftp_proxy", type=str, help="FTP proxy"),
            click.option(
                "--no-proxy", "no_proxy", type=str, help="Hosts to reach without proxy"
            ),
            click.option(
                "--auto-fix/--no-auto-fix",
                "auto_fix_findings",
                default=None,
                help="Fix findings automatically when they are no longer detected",
            ),
        ]
    )


class MonitorCommand(EntityCommand):
    """CLI command to manage monitor settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--hour-span",
                "hour_span",
                type=click.IntRange(24, 168),
                help="Hours between the executions of the monitor",
            ),
        ]
    )


@click.group("settings", cls=SystemSettingsCommand)
def settings():
    """Manage system settings."""


@click.group("monitor", cls=MonitorCommand)
def monitor():
    """Manage monitor settings."""
