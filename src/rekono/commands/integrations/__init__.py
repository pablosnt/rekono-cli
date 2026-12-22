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

    supported_commands: ClassVar[list[str]] = ["get", "update"]
    id_type = click.STRING  # Integrations are identified by their key
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all integrations or one if ID is provided",
        "update": "Enable or disable integration",
    }
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--enabled/--disabled",
            "enabled",
            required=True,
            default=None,
            help="Enable or disable integration",
        ),
    ]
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


integrations.add_command(cvecrowd)
integrations.add_command(defectdojo)
integrations.add_command(nvdnist)
integrations.add_command(smtp)
integrations.add_command(telegram)
integrations.add_command(virustotal)
integrations.add_command(vulncheck)
