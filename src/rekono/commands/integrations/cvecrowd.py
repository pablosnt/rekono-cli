"""CLI command to manage CVE Crowd settings."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.settings import SettingsCommand


class CveCrowdCommand(SettingsCommand):
    """CLI command to manage CVE Crowd settings."""

    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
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


@click.group("cvecrowd", cls=CveCrowdCommand)
def cvecrowd():
    """Manage CVE Crowd settings."""
