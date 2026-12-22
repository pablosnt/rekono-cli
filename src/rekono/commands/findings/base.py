"""Subcommands shared by the commands to manage findings entities."""

from collections.abc import Callable, Sequence

import click

from rekono.client.enums import TriageStatus
from rekono.framework.commands.subcommand import Subcommand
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


def findings_subcommands(filters: Sequence[Callable]) -> list[Subcommand]:
    """Get the subcommands to manage findings entities.

    Args:
        filters: Specific filters, that are added to the ones shared by all findings.

    Returns:
        The subcommands to get, fix and unfix findings.
    """
    return [
        Subcommand.get(
            "Get all findings or one if ID is provided",
            [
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
                *filters,
            ],
        ),
        Subcommand("fix", "post_entity", "Mark finding as fixed", action="fix"),
        Subcommand("unfix", "delete_entity", "Mark finding as not fixed", action="fix"),
    ]


def triage_findings_subcommands(filters: Sequence[Callable]) -> list[Subcommand]:
    """Get the subcommands to manage findings entities that can be triaged.

    Args:
        filters: Specific filters, that are added to the ones shared by all the findings
            that can be triaged.

    Returns:
        The subcommands to get, fix, unfix and triage findings.
    """
    return [
        *findings_subcommands(
            [
                triage_filter,
                triage_user_filter,
                triage_after_filter,
                triage_before_filter,
                *filters,
            ]
        ),
        Subcommand(
            "triage",
            "put_entity",
            "Triage finding",
            options=[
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
            ],
        ),
    ]
