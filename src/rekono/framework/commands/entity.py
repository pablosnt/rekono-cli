"""Base Rekono CLI command to make specific entity operations using API."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any, ClassVar, cast
from urllib.parse import quote

import click
from click.core import ParameterSource
from requests.models import Response

from rekono.framework.arguments import id_mandatory_argument, id_optional_argument
from rekono.framework.commands.api import ApiCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.options import (
    all_pages_option,
    download_option,
    json_option,
    limit_option,
    page_option,
)


class EntityCommand(ApiCommand):
    """Base Rekono CLI command to make specific entity operations using API."""

    subcommands: ClassVar[list[Subcommand]] = []

    @staticmethod
    def _get_subcommand(ctx: click.Context) -> Subcommand:
        """Get the definition of the current command.

        Args:
            ctx: Context of the current command. Its parent must be the entity group.

        Returns:
            The subcommand definition.
        """
        return cast(
            Subcommand,
            cast(EntityCommand, cast(click.Context, ctx.parent).command).get_subcommand(
                ctx.info_name
            ),
        )

    @staticmethod
    def _get_parameters_from_options(
        ctx: click.Context, options: dict[str, Any]
    ) -> dict[str, Any]:
        """Get the options that should be sent as entity fields or filters.

        Only the options whose value is None and the ones sent in the path are omitted.

        Args:
            ctx: Context of the current command.
            options: Values of the specific options of the command, by name.

        Returns:
            The values to send, by name.
        """
        path_options = EntityCommand._get_subcommand(ctx).path_options
        return {
            k: v for k, v in options.items() if v is not None and k not in path_options
        }

    @staticmethod
    def _get_body_from_options(
        ctx: click.Context, options: dict[str, Any]
    ) -> str | None:
        """Get the JSON body from the options provided by the user.

        Args:
            ctx: Context of the current command.
            options: Values of the specific options of the command, by name.

        Returns:
            The JSON body, or None if there are no options to send.
        """
        body = EntityCommand._get_parameters_from_options(ctx, options)
        return json.dumps(body) if body else None

    @staticmethod
    def _get_endpoint(ctx: click.Context, id: int | str | None = None) -> str:
        """Get the endpoint that the current command should call.

        Args:
            ctx: Context of the current command. Its parent must be the entity group,
                and its name determines the action.
            id: Entity Id, or None for the endpoint of all the entities.

        Returns:
            The endpoint path in /api/<entities>/[<id>/][<action>/] format, where the
            first part is replaced by the group endpoint if it's defined, and the
            action includes the values of its options.
        """
        parent = cast(click.Context, ctx.parent)
        command = cast(EntityCommand, parent.command)
        endpoint = command.endpoint or f"/api/{parent.info_name}/"
        subcommand = EntityCommand._get_subcommand(ctx)
        action = subcommand.action
        if action:
            action = action.format(
                **{
                    name: quote(str(ctx.params[name]), safe="")
                    for name in subcommand.path_options
                }
            )
        for value in [id, action]:
            if value:
                endpoint += f"{value}/"
        return endpoint

    @staticmethod
    @click.command
    @click.pass_context
    @id_optional_argument
    @all_pages_option
    @page_option
    @limit_option
    @json_option
    def get_entity(
        ctx: click.Context,
        id: int | str | None,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        json_output: str,
        pagination: bool = False,
        page: int | None = 1,
        limit: int | None = 100,
        **kwargs: Any,
    ):
        """Get one entity or all that match the filters.

        Args:
            ctx: Context of the current command.
            id: Entity Id, or None to get all the entities.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
            pagination: Get all the pages. It's ignored if there is an Id.
            page: Page to get, or None to not send it. It's ignored if there is an
                Id.
            limit: Number of entities per page, or None to not send it. It's ignored
                if there is an Id.
            **kwargs: Filters to send as query parameters. They are ignored if there
                is an Id.

        Raises:
            click.UsageError: The page is provided along with all the pages.
        """
        if pagination and ctx.get_parameter_source("page") != ParameterSource.DEFAULT:
            raise click.UsageError("--page can't be used with --all-pages")
        ctx.invoke(
            EntityCommand.get,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            parameters=[]
            if id
            else [
                f"{k}={v}"
                for k, v in EntityCommand._get_parameters_from_options(
                    ctx, {**kwargs, "page": page, "limit": limit}
                ).items()
            ],
            pagination=pagination and not id,
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
            json_output=json_output,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @json_option
    def post_entity(
        ctx: click.Context,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        json_output: str,
        id: int | None = None,
        **kwargs: Any,
    ) -> None:
        """Create an entity or perform an action on an existing one.

        Args:
            ctx: Context of the current command.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
            id: Entity Id, only needed for actions.
            **kwargs: Entity fields to send in the body. The ones without value are
                omitted.
        """
        ctx.invoke(
            EntityCommand.post,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=EntityCommand._get_body_from_options(ctx, kwargs),
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
            json_output=json_output,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @id_mandatory_argument
    @json_option
    def put_entity(
        ctx: click.Context,
        id: int,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        json_output: str,
        **kwargs: Any,
    ) -> None:
        """Update an entity.

        Args:
            ctx: Context of the current command.
            id: Id of the entity to update.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
            **kwargs: Entity fields to send in the body. The ones without value are
                omitted.
        """
        ctx.invoke(
            EntityCommand.put,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=EntityCommand._get_body_from_options(ctx, kwargs),
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
            json_output=json_output,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @id_mandatory_argument
    def delete_entity(
        ctx: click.Context,
        id: int,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        **kwargs: Any,
    ):
        """Delete an entity or revert an action on it.

        Args:
            ctx: Context of the current command.
            id: Id of the entity to delete, or whose action is reverted.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            **kwargs: Options sent in the path, that are obtained from the context.
        """
        ctx.invoke(
            EntityCommand.delete,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @json_option
    def get_single_entity(ctx: click.Context, **kwargs: Any) -> None:
        """Get the only entity of its type, without asking for its Id.

        Args:
            ctx: Context of the current command. Its parent group defines the Id.
            **kwargs: Remaining options of the get_entity method.
        """
        # Invoke the callback instead of the command to keep the current context, because
        # the endpoint is obtained from it
        ctx.invoke(
            cast(Callable, EntityCommand.get_entity.callback),
            id=cast(EntityCommand, cast(click.Context, ctx.parent).command).single_id,
            page=None,
            limit=None,
            **kwargs,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @json_option
    def put_single_entity(ctx: click.Context, **kwargs: Any) -> None:
        """Update the only entity of its type, without asking for its Id.

        Args:
            ctx: Context of the current command. Its parent group defines the Id.
            **kwargs: Remaining options of the put_entity method.
        """
        # Invoke the callback instead of the command to keep the current context, because
        # the endpoint is obtained from it
        ctx.invoke(
            cast(Callable, EntityCommand.put_entity.callback),
            id=cast(EntityCommand, cast(click.Context, ctx.parent).command).single_id,
            **kwargs,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @id_mandatory_argument
    @download_option
    def download_entity(
        ctx: click.Context,
        id: int,
        download_filepath: Path,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ) -> None:
        """Download the file related to an entity.

        Args:
            ctx: Context of the current command.
            id: Id of the entity to download.
            download_filepath: Path where the file is saved, overwriting it if it
                exists.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
        """
        client = EntityCommand._rekono_factory(url, no_verify, headers)
        response = cast(Response, client.get(EntityCommand._get_endpoint(ctx, id)))
        download_filepath.write_bytes(response.content)
        if show_headers or only_show_status_code:
            EntityCommand._display_responses(
                [response], show_headers, only_show_status_code, quiet
            )
        elif not quiet:
            click.echo(f"File saved in {download_filepath}")
