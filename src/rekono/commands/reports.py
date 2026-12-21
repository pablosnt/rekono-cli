"""CLI command to manage Report entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.client.enums import FindingType, ReportFormat, ReportStatus
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter, target_filter, task_filter


class ReportsCommand(EntityCommand):
    """CLI command to manage Report entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "delete",
        "download",
    ]  # CLI commands
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "create": "post_entity",
        "delete": "delete_entity",
        "download": "download_entity",
    }
    actions_mapping: ClassVar[dict[str, str]] = {"download": "download"}
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all reports or one if ID is provided",
        "create": "Create report from project, target or task",
        "delete": "Delete report",
        "download": "Download report file",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option("-p", "--project", "project", type=int, help="Project ID"),
        click.option("-t", "--target", "target", type=int, help="Target ID"),
        click.option("--task", "task", type=int, help="Task ID"),
        click.option(
            "-f",
            "--format",
            "format",
            type=click.Choice([t.value for t in ReportFormat]),
            default=ReportFormat.PDF.value,
            help="Report format",
        ),
        click.option(
            "--only-true-positives",
            "only_true_positives",
            is_flag=True,
            default=False,
            help="Only include findings triaged as true positives",
        ),
        click.option(
            "--include-user-input",
            "include_findings_from_user_input",
            is_flag=True,
            default=False,
            help="Include findings created from data provided by users",
        ),
        click.option(
            "--finding",
            "finding_types",
            type=click.Choice([t.value for t in FindingType]),
            multiple=True,
            help="Finding types to include in JSON and XML reports. All by default",
        ),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        task_filter,
        click.option(
            "--format",
            "report_format",
            type=click.Choice([t.value for t in ReportFormat]),
            help="Filter by format",
        ),
        click.option(
            "--status",
            "status",
            type=click.Choice([t.value for t in ReportStatus]),
            help="Filter by status",
        ),
    ]


@click.group("reports", cls=ReportsCommand)
def reports():
    """Manage reports."""
