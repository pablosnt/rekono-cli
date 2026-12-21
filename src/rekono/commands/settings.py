"""CLI command to manage system settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand


class SettingsCommand(EntityCommand):
    """CLI command to manage any settings."""

    supported_commands: ClassVar[list[str]] = ["get", "update"]  # CLI commands
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_single_entity",
        "update": "put_single_entity",
    }
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get settings",
        "update": "Update settings",
    }


class SystemSettingsCommand(SettingsCommand):
    """CLI command to manage system settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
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


class MonitorCommand(SettingsCommand):
    """CLI command to manage monitor settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--hour-span",
            "hour_span",
            type=click.IntRange(24, 168),
            help="Hours between the executions of the monitor",
        ),
    ]


@click.group("settings", cls=SystemSettingsCommand)
def settings():
    """Manage system settings."""


@click.group("monitor", cls=MonitorCommand)
def monitor():
    """Manage monitor settings."""
