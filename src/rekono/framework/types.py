"""Click types that convert the user values to the API format."""

from typing import Any

import click


class IsoDateTime(click.DateTime):
    """Date and time that is sent to the API using the ISO format."""

    def convert(
        self, value: Any, param: click.Parameter | None, ctx: click.Context | None
    ) -> Any:
        """Convert the user value to ISO format.

        Args:
            value: Date and time provided by the user, in local time.
            param: Option that is being converted, used in the error messages.
            ctx: Context of the current command, if any.

        Returns:
            The date and time in ISO format, including the local time zone.

        Raises:
            click.BadParameter: The value doesn't match any of the accepted formats.
        """
        return super().convert(value, param, ctx).astimezone().isoformat()


class PositionChoice(click.Choice):
    """Choice that is sent to the API using its position, starting by one.

    It's needed to filter by ranked values, like severities, because the API expects
    their number instead of their name.
    """

    def convert(
        self, value: Any, param: click.Parameter | None, ctx: click.Context | None
    ) -> Any:
        """Convert the user value to its position.

        Args:
            value: Choice provided by the user.
            param: Option that is being converted, used in the error messages.
            ctx: Context of the current command, if any.

        Returns:
            The position of the value in the list of choices, starting by one.

        Raises:
            click.BadParameter: The value isn't one of the choices.
        """
        return list(self.choices).index(super().convert(value, param, ctx)) + 1
