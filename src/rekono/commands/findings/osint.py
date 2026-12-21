"""CLI command to manage OSINT entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import OSINTDataType
from rekono.commands.findings.base import TriageFindingsCommand


class OSINTCommand(TriageFindingsCommand):
    """CLI command to manage OSINT entities."""

    supported_commands: ClassVar[list[str]] = [
        *TriageFindingsCommand.supported_commands,
        "target",
    ]  # CLI commands
    actions_mapping: ClassVar[dict[str, str]] = {
        **TriageFindingsCommand.actions_mapping,
        "target": "target",
    }
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        **TriageFindingsCommand.help_messages,
        "target": "Create target from OSINT data",
    }
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *TriageFindingsCommand.filter_options,
        click.option(
            "--data", "data__icontains", type=str, help="Filter by text in the data"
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


@click.group("osint", cls=OSINTCommand)
def osint():
    """Manage OSINT findings."""
