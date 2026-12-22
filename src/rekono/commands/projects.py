"""CLI command to manage Project entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import tag_filter
from rekono.framework.options import replace_tags_option, tags_option

write_options: list[Callable] = [
    click.option("-n", "--name", "name", required=True, type=str, help="Project name"),
    click.option(
        "-d",
        "--description",
        "description",
        required=True,
        type=str,
        help="Project description",
    ),
]

user_option: Callable = click.option(
    "--user", "user", required=True, type=int, help="User ID"
)


class ProjectsCommand(EntityCommand):
    """CLI command to manage Project entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all projects or one if ID is provided",
            [
                tag_filter,
                click.option(
                    "--member", "members", type=int, help="Filter by member ID"
                ),
            ],
        ),
        Subcommand.create("Create project", [*write_options, tags_option]),
        Subcommand.update("Update project", [*write_options, replace_tags_option]),
        Subcommand.delete("Delete project"),
        Subcommand(
            "add-member",
            "post_entity",
            "Add member to project",
            action="members/{user}",
            options=[user_option],
        ),
        Subcommand(
            "remove-member",
            "delete_entity",
            "Remove member from project",
            action="members/{user}",
            options=[user_option],
        ),
    ]


@click.group("projects", cls=ProjectsCommand)
def projects():
    """Manage projects."""
