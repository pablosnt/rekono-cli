"""CLI command to manage Task entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import IntensityRank, TimeUnit
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import (
    configuration_filter,
    process_filter,
    project_filter,
    target_filter,
    tool_filter,
)
from rekono.framework.types import IsoDateTime, PositionChoice


class TasksCommand(EntityCommand):
    """CLI command to manage Task entities."""

    # CLI commands
    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "cancel",
        "repeat",
    ]
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "create": "post_entity",
        "cancel": "delete_entity",
    }
    actions_mapping: ClassVar[dict[str, str]] = {"repeat": "repeat"}
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all tasks or one if ID is provided",
        "create": "Create task",
        "cancel": "Cancel task execution",
        "repeat": "Repeat task execution",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-t", "--target", "target_id", required=True, type=int, help="Target ID"
        ),
        click.option(
            "-p",
            "--process",
            "process_id",
            required=False,
            default=None,
            type=int,
            help="Process ID",
        ),
        click.option(
            "-c",
            "--configuration",
            "configuration_id",
            required=False,
            default=None,
            type=int,
            help="Configuration ID",
        ),
        click.option(
            "-i",
            "--intensity",
            "intensity",
            required=False,
            default=IntensityRank.NORMAL.value,
            type=click.Choice([t.value for t in IntensityRank]),
            help="Intensity rank",
        ),
        click.option(
            "-sat",
            "--scheduled-at",
            "scheduled_at",
            required=False,
            type=IsoDateTime(formats=["%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"]),
            help="Exactly time to scheduled task at",
        ),
        click.option(
            "-rin",
            "--repeat-in",
            "repeat_in",
            required=False,
            type=int,
            help="Repeat task periodically after some time",
        ),
        click.option(
            "-rtu",
            "--repeat-time-unit",
            "repeat_time_unit",
            required=False,
            type=click.Choice([t.value for t in TimeUnit]),
            help="Time unit to apply in repeating",
        ),
        click.option(
            "-w",
            "--wordlist",
            "wordlists",
            multiple=True,
            required=False,
            type=int,
            help="Wordlist ID",
        ),
        click.option(
            "--target-port", "target_port_id", type=int, help="Target port ID"
        ),
        click.option(
            "--input-technology",
            "input_technologies",
            multiple=True,
            type=int,
            help="Input technology ID",
        ),
        click.option(
            "--input-vulnerability",
            "input_vulnerabilities",
            multiple=True,
            type=int,
            help="Input vulnerability ID",
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        process_filter,
        configuration_filter,
        tool_filter,
        click.option(
            "--intensity",
            "intensity",
            type=PositionChoice([t.value for t in IntensityRank]),
            help="Filter by intensity",
        ),
    ]


@click.group("tasks", cls=TasksCommand)
def tasks():
    """Manage tasks."""
