"""Errors returned by the Rekono API or raised while reaching it.

They are Click exceptions, so the CLI shows them as messages without traceback.
"""

from http import HTTPStatus
from typing import IO

import click
from click.exceptions import ClickException
from requests.models import Response


class RekonoException(ClickException):
    """Error returned by the Rekono API or raised while reaching it.

    Attributes:
        response: HTTP response that caused the error, or None if the API didn't
            respond.
    """

    def __init__(self, message: str, response: Response | None = None) -> None:
        """Initialize the error.

        Args:
            message: Text shown to the user.
            response: HTTP response that caused the error, if any.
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


class ApiError(RekonoException):
    """Error status returned by the Rekono API, like a validation error."""

    def __init__(self, response: Response) -> None:
        """Initialize the error with the status and the first reason sent by the API.

        Args:
            response: HTTP response with the error status.
        """
        try:
            status = f"{response.status_code} {HTTPStatus(response.status_code).phrase}"
        except ValueError:
            status = str(response.status_code)
        try:
            body = response.json()
        except ValueError:
            body = None
        if not isinstance(body, dict) or not body:
            super().__init__(status, response)
            return
        field, message = next(iter(body.items()))
        message = str(message[0] if isinstance(message, list) and message else message)
        message = message[:1].upper() + message[1:]
        if field not in ("detail", "non_field_errors"):
            message = f"{field}: {message}"
        # Skip messages that only repeat the status, like "Not found."
        if message.lower().removesuffix(".") in status.lower():
            super().__init__(status, response)
            return
        super().__init__(f"{status} - {message}", response)
