"""CLI command to manage Report entities."""

from typing import ClassVar

import click

from rekono.client.enums import FindingType, ReportFormat, ReportStatus
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter, target_filter, task_filter


class ReportsCommand(EntityCommand):
    """CLI command to manage Report entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all reports or one if ID is provided",
            [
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
            ],
        ),
        Subcommand.create(
            "Create report from project, target or task",
            [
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
            ],
        ),
        Subcommand.delete("Delete report"),
        Subcommand(
            "download", "download_entity", "Download report file", action="download"
        ),
    ]


@click.group("reports", cls=ReportsCommand)
def reports():
    """Manage reports."""
