"""CLI commands to manage DefectDojo synchronizations and settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class DefectDojoCommand(EntityCommand):
    """CLI command to manage DefectDojo synchronizations."""

    endpoint = "/api/defectdojo/sync/"
    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand(
            "sync",
            "post_entity",
            "Synchronize project findings with DefectDojo",
            options=[
                click.option(
                    "-p",
                    "--project",
                    "project",
                    type=int,
                    required=True,
                    help="Project ID",
                ),
                click.option(
                    "--product", "product_id", type=int, help="DefectDojo product ID"
                ),
                click.option(
                    "--engagement",
                    "engagement_id",
                    type=int,
                    help="DefectDojo engagement ID",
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
            ],
        ),
        Subcommand(
            "unsync",
            "delete_entity",
            "Remove synchronization using the ID shown in the project",
        ),
    ]


class DefectDojoSettingsCommand(EntityCommand):
    """CLI command to manage DefectDojo settings."""

    endpoint = "/api/defectdojo/settings/"
    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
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
    )


@click.group("defectdojo", cls=DefectDojoCommand)
def defectdojo():
    """Manage DefectDojo synchronizations and settings."""


@defectdojo.group("settings", cls=DefectDojoSettingsCommand)
def defectdojo_settings():
    """Manage DefectDojo settings."""
