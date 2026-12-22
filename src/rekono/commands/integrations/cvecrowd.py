"""CLI command to manage CVE Crowd settings."""

from typing import ClassVar

import click

from rekono.commands.settings import settings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class CveCrowdCommand(EntityCommand):
    """CLI command to manage CVE Crowd settings."""

    subcommands: ClassVar[list[Subcommand]] = settings_subcommands(
        [
            click.option(
                "--trending-days",
                "trending_span_days",
                type=click.Choice([1, 7, 30]),
                help="Days to consider that a CVE is trending",
            ),
            click.option(
                "--execute-per-execution/--no-execute-per-execution",
                "execute_per_execution",
                default=None,
                help="Look for trending CVEs after each execution",
            ),
            click.option(
                "--api-token",
                "api_token",
                type=str,
                prompt="CVECrowd API token",
                prompt_required=False,
                hide_input=True,
                help="CVECrowd API token. Use it without value to be prompted",
            ),
        ]
    )


@click.group("cvecrowd", cls=CveCrowdCommand)
def cvecrowd():
    """Manage CVE Crowd settings."""
