"""CLI command to manage Note entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import (
    project_filter,
    tag_filter,
    target_filter,
    task_filter,
)
from rekono.framework.options import replace_tags_option, tags_option

write_options: list[Callable] = [
    click.option(
        "-p", "--project", "project", type=int, required=True, help="Project ID"
    ),
    click.option("--title", "title", type=str, required=True, help="Note title"),
    click.option("-b", "--body", "body", type=str, help="Note content in Markdown"),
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


class NotesCommand(EntityCommand):
    """CLI command to manage Note entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all notes or one if ID is provided",
            [project_filter, target_filter, task_filter, tag_filter],
        ),
        Subcommand.create(
            "Create note",
            [
                *write_options,
                click.option(
                    "--public",
                    "public",
                    is_flag=True,
                    default=False,
                    help="Share note with the project members. Notes are private by default",
                ),
                tags_option,
            ],
        ),
        Subcommand.update(
            "Update note",
            [
                *write_options,
                click.option(
                    "--public/--private",
                    "public",
                    required=True,
                    help="Share note with the project members or not",
                ),
                replace_tags_option,
            ],
        ),
        Subcommand.delete("Delete note"),
        Subcommand(
            "fork", "post_entity", "Create own copy of public note", action="fork"
        ),
    ]


@click.group("notes", cls=NotesCommand)
def notes():
    """Manage notes."""
