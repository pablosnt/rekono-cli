"""CLI command to get the CLI and the Rekono versions."""

import sys

import click
from requests.exceptions import RequestException
from requests.models import Response

from rekono import VERSION
from rekono.client.exceptions import RekonoException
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
    except (RekonoException, RequestException, KeyError) as ex:
        click.echo(
            click.style(
                ex.message
                if isinstance(ex, RekonoException)
                else "Rekono version isn't available",
                fg="red",
            ),
            err=True,
            color=True,
        )
        sys.exit(1)
