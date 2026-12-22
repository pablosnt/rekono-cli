"""CLI commands to manage integrations and their specific settings."""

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
from rekono.framework.commands.subcommand import Subcommand


class IntegrationsCommand(EntityCommand):
    """CLI command to manage Integration entities."""

    id_type = click.STRING  # Integrations are identified by their key
    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all integrations or one if ID is provided",
            [
                click.option(
                    "--enabled/--disabled",
                    "enabled",
                    default=None,
                    help="Filter by integrations that are enabled or not",
                ),
            ],
        ),
        Subcommand.update(
            "Enable or disable integration",
            [
                click.option(
                    "--enabled/--disabled",
                    "enabled",
                    required=True,
                    default=None,
                    help="Enable or disable integration",
                ),
            ],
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
