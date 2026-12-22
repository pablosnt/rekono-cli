"""Base features for Rekono CLI command."""

import json
import os
import sys
from collections.abc import Callable
from copy import deepcopy
from typing import Any, ClassVar
from urllib.parse import urlparse

import click
import requests
from requests.models import Response

from rekono.client.api import Rekono
from rekono.framework.arguments import id_mandatory_argument


class RekonoCliCommand(click.Group):
    """Base features for Rekono CLI command."""

    api_token_env = "REKONO_TOKEN"  # nosec
    backend_url_env = "REKONO_URL"
    supported_commands: ClassVar[list[str]] = []
    # Method that runs each command
    commands_mapping: ClassVar[dict[str, str]] = {}
    # Method for the commands without mapping. If None, those commands aren't available
    default_mapping: str | None = None
    # Mapping between commands and API actions on one entity. For example, "unfix" is
    # DELETE /api/<entities>/<id>/fix/, so its method is delete_entity and its action, fix
    actions_mapping: ClassVar[dict[str, str]] = {}
    endpoint: str | None = None  # Only needed if it's different from the group name
    id_type: click.ParamType = click.INT
    single_id: int | None = 1  # Id used when there is only one entity of its type
    help_messages: ClassVar[dict[str, str]] = {}
    api_options: ClassVar[list[Callable]] = []
    display_options: ClassVar[list[Callable]] = []
    write_options: ClassVar[list[Callable]] = []  # For both creation and update
    create_options: ClassVar[list[Callable]] = []  # Only for creation
    filter_options: ClassVar[list[Callable]] = []

    def list_commands(self, ctx: click.Context) -> list[str]:
        """List the names of the available commands.

        Args:
            ctx: Context of the current command.

        Returns:
            The declared commands in their original order, followed by the nested ones.
        """
        return [*self.supported_commands, *sorted(self.commands)]

    def get_command(self, ctx: click.Context, cmd_name: str) -> click.Command | None:
        """Build the command with the options that match its method.

        Args:
            ctx: Context of the current command.
            cmd_name: Command name provided by the user.

        Returns:
            The command, or None if it isn't supported or its method doesn't exist.
        """
        if cmd_name in self.commands:
            return self.commands[cmd_name]
        related_command_method = self.commands_mapping.get(
            cmd_name, self.default_mapping
        )
        if (
            cmd_name in self.supported_commands
            and related_command_method
            and hasattr(self, related_command_method)
        ):
            # Copy command, because the same method can be shared by multiple commands
            command: click.Command = deepcopy(getattr(self, related_command_method))
            command.help = self.help_messages.get(cmd_name)
            if cmd_name in self.actions_mapping:
                if related_command_method == "post_entity":
                    # Require the Id here, because post_entity doesn't declare it
                    self._apply_command_options(command, [id_mandatory_argument])
            elif related_command_method == "post_entity":
                self._apply_command_options(
                    command, [*self.write_options, *self.create_options]
                )
            elif related_command_method in ["put_entity", "put_single_entity"]:
                self._apply_command_options(command, self.write_options)
            elif related_command_method == "get_entity":
                self._apply_command_options(command, self.filter_options)
            for param in command.params:
                if param.name == "id":
                    param.type = self.id_type
            self._apply_command_options(command, self.api_options)
            self._apply_command_options(command, self.display_options)
            return command
        return None

    def _apply_command_options(
        self, command: Callable, options: list[Callable]
    ) -> Callable:
        """Add options to a command.

        Args:
            command: Command to configure, that is modified in place.
            options: Click decorators of the options to add.

        Returns:
            The same command.
        """
        for option in options:
            command = option(command)
        return command

    @classmethod
    def _get_url(cls, url: str) -> str:
        """Get the base URL from the value provided by the user.

        Args:
            url: URL provided by the user. If it has no scheme, like "localhost", the
                user is prompted for another one until it's valid.

        Returns:
            The scheme and host of the URL, including the port if there is one.
        """
        parser = urlparse(url)
        if not parser.netloc:
            click.echo(click.style("URL is invalid", fg="red"), err=True, color=True)
            url = click.prompt("URL", type=str)
            return cls._get_url(url)
        return f"{parser.scheme or 'https'}://{parser.netloc}"

    @staticmethod
    def _parse_key_value_params(items: list[str] | None) -> dict[str, str]:
        """Parse the options provided in key=value format.

        Args:
            items: Values to parse. The ones without separator are ignored.

        Returns:
            The values by key, or an empty dictionary if there are no items.
        """
        data = {}
        for item in items or []:
            if "=" in item:
                key, value = item.split("=", 1)
                data[key.strip()] = value.strip()
        return data

    @staticmethod
    def _get_body(body: str | None) -> str | None:
        """Validate the body provided by the user.

        Args:
            body: Body to validate, if any.

        Returns:
            The same body, without changes.

        Raises:
            SystemExit: The body isn't valid JSON.
        """
        if body:
            try:
                json.loads(body)
            except json.decoder.JSONDecodeError:
                click.echo(
                    click.style("Invalid JSON format for body value", fg="red"),
                    err=True,
                    color=True,
                )
                sys.exit(1)
        return body

    @staticmethod
    def _parse_endpoint(endpoint: str) -> str:
        """Remove everything but the path from the endpoint.

        Args:
            endpoint: Endpoint provided by the user, that can be a full URL.

        Returns:
            The endpoint path, without host or query parameters.
        """
        return urlparse(endpoint).path

    @classmethod
    def _rekono_factory(
        cls,
        url: str,
        no_verify: bool = False,
        headers: list[str] | None = None,
        authentication: bool = True,
    ) -> Rekono:
        """Create the API client from the values provided by the user.

        Args:
            url: Base Rekono URL. The user is prompted for another one if it's invalid.
            no_verify: Disable the TLS verification.
            headers: Extra HTTP headers in key=value format.
            authentication: Send the API token, that is obtained from the environment or
                prompted to the user. It can be disabled for public endpoints.

        Returns:
            The API client, ready to make requests.
        """
        token = None
        if authentication:
            token = os.getenv(cls.api_token_env) or click.prompt(
                "API token", type=str, hide_input=True
            )
        return Rekono(
            cls._get_url(url),
            token=token,
            headers=cls._parse_key_value_params(headers),
            verify=not no_verify,
        )

    @staticmethod
    def _get_data_from_responses(
        responses: list[Response],
    ) -> list[dict[str, Any]] | dict[str, Any]:
        """Get the data from the API responses, joining all the pages.

        Args:
            responses: API responses. The ones without a JSON body are ignored.

        Returns:
            The body itself if there is only one response and it's a single entity.
            Otherwise, a list with the entities of all the responses, that is empty if
            none of them has a JSON body.
        """
        content = []
        for response in responses:
            try:
                body = response.json()
            except requests.exceptions.JSONDecodeError:
                continue
            if isinstance(body, dict):
                body = body.get("results", body)
            if isinstance(body, list):
                content.extend(body)
            elif isinstance(body, dict):
                if len(responses) == 1:
                    return body
                content.append(body)
        return content

    @classmethod
    def _display_responses(
        cls,
        responses: list[Response],
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ) -> None:
        """Display the API responses via standard output.

        Args:
            responses: API responses to display.
            show_headers: Display each response separately, including its headers.
            only_show_status_code: Only display the status codes. It takes precedence
                over the headers.
            quiet: Don't display anything. It takes precedence over the other options.
        """
        if quiet:
            return
        if only_show_status_code or show_headers:
            for response in responses:
                if only_show_status_code:
                    click.echo(response.status_code)
                elif show_headers:
                    click.echo()
                    click.echo(
                        f"{response.request.method} {response.request.path_url} {response.status_code}"
                    )
                    for header, value in response.headers.items():
                        click.echo(f"{header}: {value}")
                    click.echo()
                    data = cls._get_data_from_responses([response])
                    click.echo(json.dumps(data, ensure_ascii=True, indent=4))
        else:
            data = cls._get_data_from_responses(responses)
            click.echo(json.dumps(data, ensure_ascii=True, indent=4))

    @classmethod
    def _save_output(cls, responses: list[Response], filepath: str | None) -> None:
        """Save the data from the responses in a JSON file.

        Args:
            responses: API responses to save.
            filepath: Path of the JSON file, that is overwritten if it exists. If it's
                None, nothing is saved.
        """
        if not filepath:
            return
        data = cls._get_data_from_responses(responses)
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=True, indent=4)
