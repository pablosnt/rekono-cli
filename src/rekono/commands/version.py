"""CLI command to get the CLI and the Rekono versions."""

import sys

import click
from requests.exceptions import RequestException, SSLError
from requests.models import Response

from rekono import VERSION
from rekono.framework.commands.command import RekonoCliCommand
from rekono.framework.options import headers_option, no_verify_option, url_option


@click.command("version")
@url_option
@headers_option
@no_verify_option
def version(url: str, headers: list[str], no_verify: bool) -> None:
    """Get CLI and Rekono versions."""
    click.echo(f"CLI: {VERSION}")
    # The API schema is public, so the API token isn't needed
    client = RekonoCliCommand._rekono_factory(
        url, no_verify, [*headers, "Accept=application/json"], authentication=False
    )
    try:
        response = client.get("/api/schema/")
        if isinstance(response, Response):
            click.echo(f"Rekono: {response.json()['info']['version']}")
    except (RequestException, KeyError) as ex:
        message = "Rekono version isn't available"
        if isinstance(ex, SSLError):
            message += ": TLS verification failed, use --no-verify to disable it"
        click.echo(click.style(message, fg="red"), err=True, color=True)
        sys.exit(1)
