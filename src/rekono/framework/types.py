"""Definition of CLI option types used by the commands."""

from typing import Any

import click


class IsoDateTime(click.DateTime):
    """Date and time that is sent to the API using the ISO format."""

    def convert(
        self, value: Any, param: click.Parameter | None, ctx: click.Context | None
    ) -> Any:
        """Convert the user value to ISO format, including the local time zone.

        Args:
            value (Any): Value provided by the user.
            param (click.Parameter | None): Option that is being converted.
            ctx (click.Context | None): Click context.

        Returns:
            Any: Date and time in ISO format.
        """
        return super().convert(value, param, ctx).astimezone().isoformat()


class PositionChoice(click.Choice):
    """Choice that is sent to the API using its position, starting by one."""

    def convert(
        self, value: Any, param: click.Parameter | None, ctx: click.Context | None
    ) -> Any:
        """Convert the user value to its position.

        Args:
            value (Any): Value provided by the user.
            param (click.Parameter | None): Option that is being converted.
            ctx (click.Context | None): Click context.

        Returns:
            Any: Position of the value.
        """
        return list(self.choices).index(super().convert(value, param, ctx)) + 1
