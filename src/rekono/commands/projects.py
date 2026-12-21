"""CLI command to manage Project entities."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.arguments import id_mandatory_argument
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import tag_filter
from rekono.framework.options import tags_option


class ProjectsCommand(EntityCommand):
    """CLI command to manage Project entities."""

    # CLI commands
    supported_commands: ClassVar[list[str]] = [
        "get",
        "create",
        "update",
        "delete",
        "add-member",
        "remove-member",
    ]
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "create": "post_entity",
        "update": "put_entity",
        "delete": "delete_entity",
        "add-member": "add_member",
        "remove-member": "remove_member",
    }
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all projects or one if ID is provided",
        "create": "Create project",
        "update": "Update project",
        "delete": "Delete project",
        "add-member": "Add member to project",
        "remove-member": "Remove member from project",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-n", "--name", "name", required=True, type=str, help="Project name"
        ),
        click.option(
            "-d",
            "--description",
            "description",
            required=True,
            type=str,
            help="Project description",
        ),
        tags_option,
    ]
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        tag_filter,
        click.option("--member", "members", type=int, help="Filter by member ID"),
    ]

    @staticmethod
    @click.command
    @click.pass_context
    @id_mandatory_argument
    @click.option("--user", "user", required=True, type=int, help="User ID")
    def add_member(
        ctx: click.Context,
        id: int,
        user: int,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ) -> None:
        """Add user as member to project.

        Args:
            ctx (click.Context): Click context.
            id (int): Project ID to remove user from.
            user (int): User ID to add to the project as member.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
        """
        ctx.invoke(
            ProjectsCommand.post,
            endpoint=f"/api/projects/{id}/members/{user}/",
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=None,
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @id_mandatory_argument
    @click.option("--user", "user", required=True, type=int, help="User ID")
    def remove_member(
        ctx: click.Context,
        id: int,
        user: int,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ) -> None:
        """Remove member from project.

        Args:
            ctx (click.Context): Click context.
            id (int): Project ID to remove user from.
            user (int): User ID to add to the project as member.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
        """
        ctx.invoke(
            ProjectsCommand.delete,
            endpoint=f"/api/projects/{id}/members/{user}/",
            url=url,
            headers=headers,
            no_verify=no_verify,
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
        )


@click.group("projects", cls=ProjectsCommand)
def projects():
    """Manage projects."""
