"""CLI command to manage OSINT entities."""

from typing import ClassVar

import click

from rekono.client.enums import OSINTDataType
from rekono.commands.findings.base import triage_findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand


class OSINTCommand(EntityCommand):
    """CLI command to manage OSINT entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        *triage_findings_subcommands(
            [
                click.option(
                    "--data",
                    "data__icontains",
                    type=str,
                    help="Filter by text in the data",
                ),
                click.option(
                    "--type",
                    "data_type",
                    type=click.Choice([t.value for t in OSINTDataType]),
                    help="Filter by data type",
                ),
                click.option(
                    "--source",
                    "source__icontains",
                    type=str,
                    help="Filter by text in the source",
                ),
            ]
        ),
        Subcommand(
            "target", "post_entity", "Create target from OSINT data", action="target"
        ),
    ]


@click.group("osint", cls=OSINTCommand)
def osint():
    """Manage OSINT findings."""
