"""Base Rekono CLI command to make specific entity operations using API."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any, ClassVar, cast

import click
from requests.models import Response

from rekono.framework.arguments import id_mandatory_argument, id_optional_argument
from rekono.framework.commands.api import ApiCommand
from rekono.framework.filters import ordering_filter, search_filter
from rekono.framework.options import download_option, json_option


class EntityCommand(ApiCommand):
    """Base Rekono CLI command to make specific entity operations using API."""

    # CLI commands
    supported_commands: ClassVar[list[str]] = ["get", "create", "update", "delete"]
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {
        "get": "get_entity",
        "create": "post_entity",
        "update": "put_entity",
        "delete": "delete_entity",
    }
    default_mapping = "post_entity"  # Default method if mapping not found
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [search_filter, ordering_filter]

    @staticmethod
    def _get_body_from_options(options: dict[str, Any]) -> str | None:
        """Get JSON body from the entity options.

        Args:
            options (dict[str, Any]): Entity options provided by the user.

        Returns:
            str | None: JSON body without the options that have no value, if any.
        """
        body = {k: v for k, v in options.items() if v is not None}
        return json.dumps(body) if body else None

    @staticmethod
    def _get_endpoint(ctx: click.Context, id: int | str | None = None) -> str:
        """Get endpoint of all the entities, a specific one or one of its actions.

        Args:
            ctx (click.Context): Click context.
            id (int | str | None, optional): Entity Id. Defaults to None.

        Returns:
            str: Endpoint related to the command.
        """
        parent = cast(click.Context, ctx.parent)
        command = cast(EntityCommand, parent.command)
        endpoint = command.endpoint or f"/api/{parent.info_name}/"
        action = command.actions_mapping.get(cast(str, ctx.info_name))
        for value in [id, action]:
            if value:
                endpoint += f"{value}/"
        return endpoint

    @staticmethod
    @click.command
    @click.pass_context
    @id_optional_argument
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
        pagination: bool = True,
        **kwargs: Any,
    ):
        """GET request to retrieve specific entities via Rekono API.

        Args:
            ctx (click.Context): Click context.
            id (Optional[Union[int, str]]): Entity Id to retrieve.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
            json_output (str): Filepath to the JSON file where content should be saved.
            pagination (bool, optional): Get all pages if there is no Id. Defaults to True.
            kwargs (Any): Filters that will be sent as query parameters if there is no Id.
        """
        ctx.invoke(
            EntityCommand.get,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            parameters=[]
            if id
            else [f"{k}={v}" for k, v in kwargs.items() if v is not None],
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
        """POST request to create entity or perform action on it via Rekono API.

        Args:
            ctx (click.Context): Click context.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
            json_output (str): Filepath to the JSON file where content should be saved.
            id (int | None, optional): Entity Id, only for actions. Defaults to None.
            kwargs (Any): Variable fields that will be sent as body
        """
        ctx.invoke(
            EntityCommand.post,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=EntityCommand._get_body_from_options(kwargs),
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
        """PUT request to update specific entity via Rekono API.

        Args:
            ctx (click.Context): Click context.
            id (int): Entity Id to updae.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
            json_output (str): Filepath to the JSON file where content should be saved.
            kwargs (Any): Variable fields that will be sent as body.
        """
        ctx.invoke(
            EntityCommand.put,
            endpoint=EntityCommand._get_endpoint(ctx, id),
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=EntityCommand._get_body_from_options(kwargs),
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
    ):
        """DELETE request to remove entity or revert action on it via Rekono API.

        Args:
            ctx (click.Context): Click context.
            id (int): Entity Id to remove.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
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
        """GET request to retrieve the only entity of its type via Rekono API.

        Args:
            ctx (click.Context): Click context.
            kwargs (Any): Same options as the get_entity method.
        """
        # The callback is needed to keep the context of the current command
        ctx.invoke(
            cast(Callable, EntityCommand.get_entity.callback),
            id=cast(EntityCommand, cast(click.Context, ctx.parent).command).single_id,
            pagination=False,
            **kwargs,
        )

    @staticmethod
    @click.command
    @click.pass_context
    @json_option
    def put_single_entity(ctx: click.Context, **kwargs: Any) -> None:
        """PUT request to update the only entity of its type via Rekono API.

        Args:
            ctx (click.Context): Click context.
            kwargs (Any): Same options as the put_entity method.
        """
        # The callback is needed to keep the context of the current command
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
        """GET request to download the file related to specific entity via Rekono API.

        Args:
            ctx (click.Context): Click context.
            id (int): Entity Id to download.
            download_filepath (Path): Filepath where the file should be saved.
            url (str): Rekono base URL.
            headers (List[str]): HTTP headers to send in key=value format.
            no_verify (bool): Disable TLS validation.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Just display HTTP response status code.
            quiet (bool): Don't display anything from response.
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
