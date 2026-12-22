"""Click arguments shared by multiple commands."""

from collections.abc import Callable

import click

endpoint_argument: Callable = click.argument("endpoint", type=str, nargs=1)

id_optional_argument: Callable = click.argument("id", type=int, nargs=1, required=False)

id_mandatory_argument: Callable = click.argument("id", type=int, nargs=1)
