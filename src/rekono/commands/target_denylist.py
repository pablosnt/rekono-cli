"""CLI command to manage TargetDenylist entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand


class TargetDenylistCommand(EntityCommand):
    """CLI command to manage TargetDenylist entities."""

    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all denied targets or one if ID is provided",
        "create": "Add target to the denylist",
        "update": "Update denied target",
        "delete": "Remove target from the denylist",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-t",
            "--target",
            "target",
            type=str,
            required=True,
            help="Target or regular expression to deny",
        ),
    ]


@click.group("target-denylist", cls=TargetDenylistCommand)
def target_denylist():
    """Manage targets that can't be scanned."""
