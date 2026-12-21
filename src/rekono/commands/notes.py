"""CLI command to manage Note entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import (
    project_filter,
    tag_filter,
    target_filter,
    task_filter,
)
from rekono.framework.options import tags_option


class NotesCommand(EntityCommand):
    """CLI command to manage Note entities."""

    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "update",
        "delete",
        "fork",
    ]  # CLI commands
    actions_mapping: ClassVar[dict[str, str]] = {"fork": "fork"}
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all notes or one if ID is provided",
        "create": "Create note",
        "update": "Update note",
        "delete": "Delete note",
        "fork": "Create own copy of public note",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-p", "--project", "project", type=int, required=True, help="Project ID"
        ),
        click.option("--title", "title", type=str, required=True, help="Note title"),
        click.option("-b", "--body", "body", type=str, help="Note content in Markdown"),
        click.option(
            "--public",
            "public",
            is_flag=True,
            default=False,
            help="Share note with the project members. Notes are private by default",
        ),
        tags_option,
        click.option("--target", "target_id", type=int, help="Related target ID"),
        click.option("--task", "task_id", type=int, help="Related task ID"),
        click.option("--osint", "osint_id", type=int, help="Related OSINT ID"),
        click.option("--host", "host_id", type=int, help="Related host ID"),
        click.option("--port", "port_id", type=int, help="Related port ID"),
        click.option("--path", "path_id", type=int, help="Related path ID"),
        click.option(
            "--credential", "credential_id", type=int, help="Related credential ID"
        ),
        click.option(
            "--technology", "technology_id", type=int, help="Related technology ID"
        ),
        click.option(
            "--vulnerability",
            "vulnerability_id",
            type=int,
            help="Related vulnerability ID",
        ),
        click.option("--exploit", "exploit_id", type=int, help="Related exploit ID"),
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
        task_filter,
        tag_filter,
    ]


@click.group("notes", cls=NotesCommand)
def notes():
    """Manage notes."""
