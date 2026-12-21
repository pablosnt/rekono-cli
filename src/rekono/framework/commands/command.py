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

    # Environment variables
    # Environment variable to set API token
    api_token_env = "REKONO_TOKEN"  # nosec
    backend_url_env = "REKONO_URL"  # Environment variable to set backend
    # Initialization of variables
    supported_commands: ClassVar[list[str]] = []  # List of supported commands
    # Mapping between commands and methods
    commands_mapping: ClassVar[dict[str, str]] = {}
    default_mapping: str | None = None  # Default method if mapping not found
    # Mapping between commands and API actions on one entity. For example, "unfix" is
    # DELETE /api/<entities>/<id>/fix/, so its method is delete_entity and its action, fix
    actions_mapping: ClassVar[dict[str, str]] = {}
    endpoint: str | None = None  # API endpoint, only needed if name is different
    id_type: click.ParamType = click.INT  # Type of the entity Ids
    single_id: int | None = 1  # Id used when there is only one entity of its type
    help_messages: ClassVar[dict[str, str]] = {}  # Help messages for each command
    api_options: ClassVar[list[Callable]] = []  # API options for all commands
    display_options: ClassVar[list[Callable]] = []  # Display options for all commands
    write_options: ClassVar[list[Callable]] = []  # Specific options for post and put
    create_options: ClassVar[list[Callable]] = []  # Specific options for post only
    filter_options: ClassVar[list[Callable]] = []  # Specific options for get

    def list_commands(self, ctx: click.Context) -> list[str]:
        """Return list of CLI commands.

        Args:
            ctx (click.Context): Click context.

        Returns:
            List[str]: List of CLI commands.
        """
        return [*self.supported_commands, *sorted(self.commands)]

    def get_command(self, ctx: click.Context, cmd_name: str) -> click.Command | None:
        """Get CLI command by name.

        Args:
            ctx (click.Context): Click context.
            cmd_name (str): Command name.

        Returns:
            Optional[click.Command]: Click command.
        """
        if cmd_name in self.commands:  # Nested command
            return self.commands[cmd_name]
        # Get mapped method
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
            command.help = self.help_messages.get(cmd_name)  # Set help message
            if cmd_name in self.actions_mapping:
                # Action on an existing entity, like "fork"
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
                    param.type = self.id_type  # Set type of the entity Id
            # Set base API options
            self._apply_command_options(command, self.api_options)
            # Set base display options
            self._apply_command_options(command, self.display_options)
            return command
        return None

    def _apply_command_options(
        self, command: Callable, options: list[Callable]
    ) -> Callable:
        """Apply multiple options to specific command.

        Args:
            command (Callable): Command to configure
            options (List[Callable]): List of options to apply

        Returns:
            Callable: Configured command
        """
        for option in options:
            command = option(command)
        return command

    @classmethod
    def _get_url(cls, url: str) -> str:
        """Get valid Rekono base URL from the user provided value.

        Args:
            url (str): User provided URL.

        Returns:
            str: Valid Rekono URL.
        """
        parser = urlparse(url)  # Parse provided URL
        if not parser.netloc:  # Invalid URL
            click.echo(click.style("URL is invalid", fg="red"), err=True, color=True)
            url = click.prompt("URL", type=str)  # Ask user for base URL
            return cls._get_url(url)  # Retry URL validation
        return f"{parser.scheme or 'https'}://{parser.netloc}"

    @staticmethod
    def _parse_key_value_params(items: list[str] | None) -> dict[str, str]:
        """Parse key=value options.

        Args:
            items (Optional[List[str]]): List of key=value values.

        Returns:
            Dict[str, str]: Dictionary with all keys and values.
        """
        data = {}
        for item in items or []:
            if "=" in item:  # Check separator
                key, value = item.split("=", 1)  # Get key and value
                data[key.strip()] = value.strip()
        return data

    @staticmethod
    def _get_body(body: str | None) -> str | None:
        """Validate body value to be sent via HTTP.

        Args:
            body (Optional[str]): Body value.

        Returns:
            Optional[str]: Validated body value.
        """
        if body:
            try:
                json.loads(body)  # Try to parse body value
            except json.decoder.JSONDecodeError:  # Invalid body value
                click.echo(
                    click.style("Invalid JSON format for body value", fg="red"),
                    err=True,
                    color=True,
                )
                sys.exit(1)
        return body

    @staticmethod
    def _parse_endpoint(endpoint: str) -> str:
        """Get valid endpoint value without parameters or other URL information.

        Args:
            endpoint (str): Endpoint value provided by user.

        Returns:
            str: Valid endpoint value.
        """
        return urlparse(endpoint).path

    @classmethod
    def _rekono_factory(
        cls, url: str, no_verify: bool = False, headers: list[str] | None = None
    ) -> Rekono:
        """Create Rekono client entity.

        Args:
            url (str): Base Rekono URL.
            no_verify (bool, optional): Disable TLS validation. Defaults to False.
            headers (Optional[List[str]], optional): Extra HTTP request headers. Defaults to None.

        Returns:
            Rekono: Rekono API client.
        """
        token = os.getenv(cls.api_token_env)  # Get API token from environment
        if not token:  # API token is not provided
            # Ask for API token
            token = click.prompt("API token", type=str, hide_input=True)
        return Rekono(  # Create Rekono API client
            cls._get_url(url),  # Get valid Rekono URL
            token=token,
            headers=cls._parse_key_value_params(headers),  # Get HTTP headers
            verify=not no_verify,
        )

    @staticmethod
    def _get_data_from_responses(
        responses: list[Response],
    ) -> list[dict[str, Any]] | dict[str, Any]:
        """Get data from Rekono API responses.

        Args:
            responses (List[Response]): List of Rekono API responses.

        Returns:
            Union[List[Dict[str, Any]], Dict[str, Any]]: Data returned by Rekono.
        """
        content = []
        for response in responses:  # For each response
            try:
                body = response.json()  # Parse JSON body from response
            except requests.exceptions.JSONDecodeError:
                continue
            if isinstance(body, dict):  # Response body is a dictionary
                body = body.get("results", body)  # Get results field if it exists
            if isinstance(body, list):  # Content is a list
                content.extend(body)  # Save content
            elif isinstance(body, dict):  # Content is a dictionary
                if len(responses) == 1:  # Only one response
                    return body  # Return response content
                content.append(body)  # Save content
        return content

    @classmethod
    def _display_responses(
        cls,
        responses: list[Response],
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ) -> None:
        """Display Rekono API responses via standard output.

        Args:
            responses (List[Response]): Rekono API responses.
            show_headers (bool): Display HTTP response headers.
            only_show_status_code (bool): Only display status code from HTTP response.
            quiet (bool): Don't display anything from response.
        """
        if quiet:  # No content should be displayed
            return
        if only_show_status_code or show_headers:
            # Headers or status should be displayed
            for response in responses:  # For each response
                if only_show_status_code:  # Just display status code
                    click.echo(response.status_code)
                elif show_headers:  # Show response headers
                    click.echo()
                    # Display HTTP request and response summary
                    click.echo(
                        f"{response.request.method} {response.request.path_url} {response.status_code}"
                    )
                    for header, value in response.headers.items():
                        # Display HTTP response headers
                        click.echo(f"{header}: {value}")
                    click.echo()
                    # Get content from response
                    data = cls._get_data_from_responses([response])
                    # Display content via standard output
                    click.echo(json.dumps(data, ensure_ascii=True, indent=4))
        else:  # Standard display options
            data = cls._get_data_from_responses(responses)  # Get content from responses
            # Display content via standard output
            click.echo(json.dumps(data, ensure_ascii=True, indent=4))

    @classmethod
    def _save_output(cls, responses: list[Response], filepath: str | None) -> None:
        """Save responses content in JSON file.

        Args:
            responses (List[Response]): Rekono API responses.
            filepath (Optional[str]): Filepath to the JSON file where content should be saved.
        """
        if not filepath:  # JSON filepath isn't provided
            return
        data = cls._get_data_from_responses(responses)  # Get data from responses
        with open(filepath, "w", encoding="utf-8") as file:  # Open JSON file
            # Write content in JSON file
            json.dump(data, file, ensure_ascii=True, indent=4)
