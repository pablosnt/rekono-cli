"""CLI command to manage Integration entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.commands.integrations.cvecrowd import cvecrowd
from rekono.commands.integrations.defectdojo import defectdojo
from rekono.commands.integrations.nvdnist import nvdnist
from rekono.commands.integrations.smtp import smtp
from rekono.commands.integrations.telegram import telegram
from rekono.commands.integrations.virustotal import virustotal
from rekono.commands.integrations.vulncheck import vulncheck
from rekono.framework.commands.entity import EntityCommand


class IntegrationsCommand(EntityCommand):
    """CLI command to manage Integration entities."""

    supported_commands: ClassVar[list[str]] = ["get", "update"]  # CLI commands
    id_type = click.STRING  # Integrations are identified by their key
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all integrations or one if ID is provided",
        "update": "Enable or disable integration",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--enabled/--disabled",
            "enabled",
            required=True,
            default=None,
            help="Enable or disable integration",
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        click.option(
            "--enabled/--disabled",
            "enabled",
            default=None,
            help="Filter by integrations that are enabled or not",
        ),
    ]


@click.group("integrations", cls=IntegrationsCommand)
def integrations():
    """Manage integrations."""


# Add CLI command of each platform
integrations.add_command(cvecrowd)
integrations.add_command(defectdojo)
integrations.add_command(nvdnist)
integrations.add_command(smtp)
integrations.add_command(telegram)
integrations.add_command(virustotal)
integrations.add_command(vulncheck)
