"""Base Rekono CLI command to make API requests."""

from collections.abc import Callable
from pathlib import Path
from typing import ClassVar

import click

from rekono.framework.arguments import endpoint_argument
from rekono.framework.commands.command import RekonoCliCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.options import (
    all_pages_option,
    body_option,
    file_option,
    headers_option,
    json_option,
    no_verify_option,
    parameters_option,
    quiet_option,
    show_headers_option,
    show_status_code_option,
    url_option,
)


class ApiCommand(RekonoCliCommand):
    """Base Rekono CLI command to make API requests."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand("get", "get", "GET request to Rekono API"),
        Subcommand("post", "post", "POST request to Rekono API"),
        Subcommand("put", "put", "PUT request to Rekono API"),
        Subcommand("delete", "delete", "DELETE request to Rekono API"),
    ]
    api_options: ClassVar[list[Callable]] = [
        url_option,
        headers_option,
        no_verify_option,
    ]
    display_options: ClassVar[list[Callable]] = [
        show_headers_option,
        show_status_code_option,
        quiet_option,
    ]

    @staticmethod
    @click.command
    @endpoint_argument
    @parameters_option
    @all_pages_option
    @json_option
    def get(
        endpoint: str,
        url: str,
        headers: list[str],
        no_verify: bool,
        parameters: list[str],
        pagination: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        json_output: str,
    ):
        """Perform a GET request to any API endpoint.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix. It can be a
                full URL, but everything except its path is ignored.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            parameters: Query parameters in key=value format.
            pagination: Request all the pages instead of only the first one.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
        """
        client = ApiCommand._rekono_factory(url, no_verify, headers)
        response_or_responses = client.get(
            ApiCommand._parse_endpoint(endpoint),
            parameters=ApiCommand._parse_key_value_params(parameters),
            pagination=pagination,
        )
        responses = (
            response_or_responses
            if isinstance(response_or_responses, list)
            else [response_or_responses]
        )
        ApiCommand._display_responses(
            responses, show_headers, only_show_status_code, quiet
        )
        ApiCommand._save_output(responses, json_output)

    @staticmethod
    @click.command
    @endpoint_argument
    @body_option
    @file_option
    @json_option
    def post(
        endpoint: str,
        url: str,
        headers: list[str],
        no_verify: bool,
        body: str,
        filepath: str,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        json_output: str,
    ):
        """Perform a POST request to any API endpoint.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix. It can be a
                full URL, but everything except its path is ignored.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            body: HTTP body in JSON format. If there is a file, its fields are sent
                as form data.
            filepath: File to upload, if any.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
        """
        client = ApiCommand._rekono_factory(url, no_verify, headers)
        response = client.post(
            ApiCommand._parse_endpoint(endpoint),
            ApiCommand._get_body(body),
            Path(filepath) if filepath else None,
        )
        ApiCommand._display_responses(
            [response], show_headers, only_show_status_code, quiet
        )
        ApiCommand._save_output([response], json_output)

    @staticmethod
    @click.command
    @endpoint_argument
    @body_option
    @json_option
    def put(
        endpoint: str,
        url: str,
        headers: list[str],
        no_verify: bool,
        body: str,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
        json_output: str,
    ):
        """Perform a PUT request to any API endpoint.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix. It can be a
                full URL, but everything except its path is ignored.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            body: HTTP body in JSON format.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
        """
        client = ApiCommand._rekono_factory(url, no_verify, headers)
        response = client.put(
            ApiCommand._parse_endpoint(endpoint), ApiCommand._get_body(body)
        )
        ApiCommand._display_responses(
            [response], show_headers, only_show_status_code, quiet
        )
        ApiCommand._save_output([response], json_output)

    @staticmethod
    @click.command
    @endpoint_argument
    def delete(
        endpoint: str,
        url: str,
        headers: list[str],
        no_verify: bool,
        show_headers: bool,
        only_show_status_code: bool,
        quiet: bool,
    ):
        """Perform a DELETE request to any API endpoint.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix. It can be a
                full URL, but everything except its path is ignored.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
        """
        client = ApiCommand._rekono_factory(url, no_verify, headers)
        response = client.delete(ApiCommand._parse_endpoint(endpoint))
        ApiCommand._display_responses(
            [response], show_headers, only_show_status_code, quiet
        )
