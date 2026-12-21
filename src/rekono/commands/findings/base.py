"""Base CLI commands to manage findings entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import TriageStatus
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import (
    execution_filter,
    executor_filter,
    fixed_after_filter,
    fixed_before_filter,
    fixed_filter,
    project_filter,
    target_filter,
    task_filter,
    tool_filter,
    triage_after_filter,
    triage_before_filter,
    triage_filter,
    triage_user_filter,
    user_input_filter,
)


class FindingsCommand(EntityCommand):
    """CLI command to manage findings entities."""

    # CLI commands
    supported_commands: ClassVar[list[str]] = ["get", "fix", "unfix"]
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "unfix": "delete_entity",
    }
    actions_mapping: ClassVar[dict[str, str]] = {"fix": "fix", "unfix": "fix"}
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all findings or one if ID is provided",
        "fix": "Mark finding as fixed",
        "unfix": "Mark finding as not fixed",
    }
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        task_filter,
        tool_filter,
        fixed_filter,
        fixed_after_filter,
        fixed_before_filter,
        execution_filter,
        executor_filter,
        user_input_filter,
    ]


class TriageFindingsCommand(FindingsCommand):
    """CLI command to manage findings entities that can be triaged."""

    # CLI commands
    supported_commands: ClassVar[list[str]] = [
        *FindingsCommand.supported_commands,
        "triage",
    ]
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        **FindingsCommand.commands_mapping,
        "triage": "put_entity",
    }
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        **FindingsCommand.help_messages,
        "triage": "Triage finding",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "--status",
            "triage_status",
            type=click.Choice([t.value for t in TriageStatus]),
            required=True,
            help="Triage status",
        ),
        click.option(
            "-c", "--comment", "triage_comment", type=str, help="Triage comment"
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *FindingsCommand.filter_options,
        triage_filter,
        triage_user_filter,
        triage_after_filter,
        triage_before_filter,
    ]
