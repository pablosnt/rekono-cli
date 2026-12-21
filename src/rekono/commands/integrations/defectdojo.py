"""CLI commands to manage DefectDojo synchronizations and settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand
from rekono.framework.commands.entity import EntityCommand


class DefectDojoCommand(EntityCommand):
    """CLI command to manage DefectDojo synchronizations."""

    supported_commands: ClassVar[list[str]] = ["sync", "unsync"]  # CLI commands
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "sync": "post_entity",
        "unsync": "delete_entity",
    }
    endpoint = "/api/defectdojo/sync/"
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "sync": "Synchronize project findings with DefectDojo",
        "unsync": "Remove synchronization using the ID shown in the project",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-p", "--project", "project", type=int, required=True, help="Project ID"
        ),
        click.option("--product", "product_id", type=int, help="DefectDojo product ID"),
        click.option(
            "--engagement", "engagement_id", type=int, help="DefectDojo engagement ID"
        ),
        click.option(
            "--reimport",
            "reimport",
            is_flag=True,
            default=False,
            help="Reimport findings in the existing DefectDojo tests, instead of creating new ones",
        ),
        click.option(
            "--close-old-findings",
            "close_old_findings",
            is_flag=True,
            default=False,
            help="Close DefectDojo findings that are no longer detected",
        ),
    ]


class DefectDojoSettingsCommand(SettingsCommand):
    """CLI command to manage DefectDojo settings."""

    endpoint = "/api/defectdojo/settings/"
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option("--server", "server", type=str, help="DefectDojo URL"),
        click.option(
            "--tls-validation/--no-tls-validation",
            "tls_validation",
            default=None,
            help="Validate TLS certificate of the server",
        ),
        click.option("--tag", "tag", type=str, help="Tag to add in DefectDojo"),
        click.option(
            "--api-token",
            "api_token",
            type=str,
            prompt="DefectDojo API token",
            prompt_required=False,
            hide_input=True,
            help="DefectDojo API token. Use it without value to be prompted",
        ),
    ]


@click.group("defectdojo", cls=DefectDojoCommand)
def defectdojo():
    """Manage DefectDojo synchronizations and settings."""


@defectdojo.group("settings", cls=DefectDojoSettingsCommand)
def defectdojo_settings():
    """Manage DefectDojo settings."""
