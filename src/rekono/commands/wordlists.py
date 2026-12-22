"""CLI command to manage Wordlist entities."""

import json
from collections.abc import Callable
from typing import Any, ClassVar

import click

from rekono.client.enums import WordlistType
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.options import json_option

name_option: Callable = click.option(
    "-n", "--name", "name", required=True, type=str, help="Wordlist name"
)


def type_option(default: str | None) -> Callable:
    """Get the option to set the wordlist type.

    Args:
        default: Type used if the option isn't provided. None to make it required,
            because updates replace the current type.

    Returns:
        The Click decorator of the option.
    """
    defaults = {"default": default, "show_default": True} if default else {}
    return click.option(
        "-t",
        "--type",
        "type",
        required=default is None,
        type=click.Choice([t.value for t in WordlistType]),
        help="Wordlist type",
        **defaults,
    )


class WordlistsCommand(EntityCommand):
    """CLI command to manage Wordlist entities."""

    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all wordlists or one if ID is provided",
            [
                click.option(
                    "--type",
                    "type",
                    type=click.Choice([t.value for t in WordlistType]),
                    help="Filter by wordlist type",
                ),
            ],
        ),
        Subcommand.create(
            "Create wordlist", [name_option, type_option(WordlistType.ENDPOINT.value)]
        ),
        Subcommand.update("Update wordlist", [name_option, type_option(None)]),
        Subcommand.delete("Delete wordlist"),
    ]

    @staticmethod
    @click.command
    @click.pass_context
    @click.option(
        "-f",
        "--file",
        "filepath",
        required=True,
        type=click.Path(exists=True),
        help="Wordlists file",
    )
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
        **kwargs: Any,
    ) -> None:
        """Create a wordlist from a file.

        This overrides the base method to upload the required file.

        Args:
            ctx: Context of the current command.
            url: Base Rekono URL.
            headers: Extra HTTP headers in key=value format.
            no_verify: Disable the TLS verification.
            show_headers: Display the response headers along with the data.
            only_show_status_code: Only display the response status code.
            quiet: Don't display anything from the response.
            json_output: Path of the JSON file where the data is saved, if any.
            **kwargs: Path of the wordlist file, as filepath, and the wordlist fields to
                send in the body.
        """
        filepath = kwargs.pop("filepath")
        ctx.invoke(
            WordlistsCommand.post,
            endpoint="/api/wordlists/",
            url=url,
            headers=headers,
            no_verify=no_verify,
            body=json.dumps(kwargs),
            show_headers=show_headers,
            only_show_status_code=only_show_status_code,
            quiet=quiet,
            json_output=json_output,
            filepath=filepath,
        )


@click.group("wordlists", cls=WordlistsCommand)
def wordlists():
    """Manage wordlists."""
