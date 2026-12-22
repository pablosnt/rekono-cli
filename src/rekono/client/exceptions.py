"""Errors returned by the Rekono API.

They are Click exceptions, so the CLI shows them as messages without traceback.
"""

from typing import IO

import click
from click.exceptions import ClickException
from requests.models import Response


class RekonoException(ClickException):
    """Error returned by the Rekono API.

    Attributes:
        response: HTTP response that caused the error.
    """

    def __init__(self, message: str, response: Response) -> None:
        """Initialize the error.

        Args:
            message: Text shown to the user.
            response: HTTP response that caused the error.
        """
        self.response = response
        super().__init__(message)

    def show(self, file: IO | None = None) -> None:
        """Show the message in red via standard error.

        Args:
            file: Ignored, it's only accepted for compatibility with Click.
        """
        click.echo(click.style(self.message, fg="red"), err=True, color=True)


class AuthenticationError(RekonoException):
    """Missing or invalid API token."""

    def __init__(self, response: Response) -> None:
        """Initialize the error with a fixed message.

        Args:
            response: HTTP response with the 401 status.
        """
        super().__init__("Unauthorized: Invalid Rekono API token", response)


class AuthorizationError(RekonoException):
    """Lack of permissions to perform the requested action."""

    def __init__(self, response: Response) -> None:
        """Initialize the error with a fixed message.

        Args:
            response: HTTP response with the 403 status.
        """
        super().__init__(
            "Unauthorized: User hasn't required permissions to perform this action",
            response,
        )
