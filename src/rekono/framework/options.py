"""Click options shared by multiple commands."""

from collections.abc import Callable
from pathlib import Path

import click

from rekono.framework.commands.command import RekonoCliCommand

url_option: Callable = click.option(
    "-u",
    "--url",
    "url",
    type=str,
    required=True,
    envvar=RekonoCliCommand.backend_url_env,
    default="https://localhost",
    show_default=True,
    help="Base URL to the Rekono backend",
)

headers_option: Callable = click.option(
    "-h",
    "--header",
    "headers",
    multiple=True,
    type=str,
    required=False,
    default=[],
    help='HTTP header to send in format "<key>=value"',
)

no_verify_option: Callable = click.option(
    "--no-verify",
    "no_verify",
    is_flag=True,
    default=False,
    envvar=RekonoCliCommand.no_verify_env,
    help="Disable TLS verification",
)

parameters_option: Callable = click.option(
    "-p",
    "--parameter",
    "parameters",
    multiple=True,
    type=str,
    required=False,
    default=[],
    help='HTTP parameter to send in format "<key>=value"',
)

body_option: Callable = click.option(
    "-b", "--body", "body", type=str, required=False, help="HTTP body to send in JSON"
)

file_option: Callable = click.option(
    "-f",
    "--file",
    "filepath",
    type=click.Path(exists=True, path_type=Path),
    required=False,
    default=None,
    help="File to upload",
)

all_pages_option: Callable = click.option(
    "-a",
    "--all-pages",
    "pagination",
    is_flag=True,
    default=False,
    help="Perform pagination over all pages",
)

page_option: Callable = click.option(
    "--page",
    "page",
    type=click.IntRange(min=1),
    default=1,
    show_default=True,
    help="Page to get",
)

limit_option: Callable = click.option(
    "-l",
    "--limit",
    "limit",
    type=click.IntRange(min=1, max=1000),
    default=100,
    show_default=True,
    help="Number of entities per page",
)

show_headers_option: Callable = click.option(
    "-s",
    "--show-headers",
    "show_headers",
    is_flag=True,
    default=False,
    help="Show response headers",
)

show_status_code_option: Callable = click.option(
    "--status-code",
    "only_show_status_code",
    is_flag=True,
    default=False,
    help="Only show response status code",
)

quiet_option: Callable = click.option(
    "--quiet",
    "quiet",
    is_flag=True,
    default=False,
    help="Don't show anything from response",
)

json_option: Callable = click.option(
    "-j",
    "--json",
    "json_output",
    type=str,
    required=False,
    help="Save response data in JSON file",
)

tags_option: Callable = click.option(
    "-t",
    "--tag",
    "tags",
    multiple=True,
    type=str,
    required=False,
    default=[],
    help="Related tags",
)

# Updates replace all the tags, so the current ones are removed if none are provided
replace_tags_option: Callable = click.option(
    "-t",
    "--tag",
    "tags",
    multiple=True,
    type=str,
    help="Related tags, that replace the current ones. All are removed if none",
)

download_option: Callable = click.option(
    "-o",
    "--output",
    "download_filepath",
    type=click.Path(dir_okay=False, writable=True, path_type=Path),
    required=True,
    help="Filepath where the downloaded file should be saved",
)
