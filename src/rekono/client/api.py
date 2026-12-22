"""HTTP client for the Rekono API."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import requests
import urllib3
from requests.adapters import HTTPAdapter, Retry
from requests.exceptions import (
    ConnectionError,
    RequestException,
    RetryError,
    SSLError,
    Timeout,
)
from requests.models import Response

from rekono.client.exceptions import (
    ApiError,
    AuthenticationError,
    AuthorizationError,
    RekonoException,
)


class Rekono:
    """HTTP client for the Rekono API.

    Requests are retried on connection errors and, except for POST, also on
    throttling and server errors.

    Attributes:
        timeout: Seconds to wait for the connection and for the response.
        url: Base URL that is prepended to all the endpoints.
        token: API token, or None if only public endpoints will be called.
        headers: HTTP headers sent in all the requests, including the API token.
        verify: False if the TLS certificate of the server isn't verified.
        session: HTTP session where the retries are configured.
    """

    timeout = (5, 30)

    def __init__(
        self,
        url: str,
        token: str | None = None,
        headers: dict[str, str] | None = None,
        verify: bool = True,
    ) -> None:
        """Configure the HTTP session and the common headers.

        Args:
            url: Base Rekono URL, without the API path.
            token: API token, not needed for public endpoints.
            headers: Extra HTTP headers to send in all the requests.
            verify: Verify the TLS certificate. If False, the related warnings are
                disabled for the whole process.
        """
        self.url = url
        self.token = token
        self.headers = {**(headers or {})}
        if self.token:
            self.headers["Authorization"] = f"Token {self.token}"
        self.verify = verify
        if not self.verify:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        self.session = requests.Session()
        retries = Retry(
            total=5, backoff_factor=0.1, status_forcelist=[429, 500, 502, 503, 504]
        )
        self.session.mount(self.url, HTTPAdapter(max_retries=retries))

    def _get_endpoint(self, endpoint: str) -> str:
        """Get the endpoint in the format expected by the Rekono API.

        Args:
            endpoint: Endpoint path, like "/api/tools/", "/tools" or "tools". If the
                prefix is included, it must start with a slash.

        Returns:
            The endpoint path in /api/<endpoint>/ format.
        """
        if not endpoint.startswith("/api/"):
            endpoint = endpoint.removeprefix("/")
            endpoint = "/api/" + endpoint
        if not endpoint.endswith("/"):
            endpoint += "/"
        return endpoint

    def _request(
        self,
        method: Callable,
        endpoint: str,
        parameters: dict[str, Any] | None = None,
        body: str | None = None,
        files: dict[str, Any] | None = None,
    ) -> Response:
        """Perform an HTTP request to the Rekono API.

        Args:
            method: Session method that performs the request, like session.get.
            endpoint: Endpoint to call, with or without the /api/ prefix.
            parameters: Query parameters to send.
            body: JSON body or, if there are files, the form fields sent with them.
            files: Files to send as multipart form, by field name.

        Returns:
            The API response, whose status is never an error.

        Raises:
            AuthenticationError: The API token is missing or invalid.
            AuthorizationError: The user doesn't have the required permissions.
            ApiError: The API returned any other error status. POST requests aren't
                retried on throttling and server errors, so they also raise it.
            RekonoException: The request failed because the TLS verification failed,
                the server can't be reached or doesn't respond, or it kept returning
                throttling or server errors after all the retries.
        """
        if files:
            # Let requests set the multipart Content-Type, as it includes the boundary
            self.headers.pop("Content-Type", None)
        else:
            self.headers["Content-Type"] = "application/json"
        url = self.url + self._get_endpoint(endpoint)
        try:
            response = method(
                url,
                params=parameters,
                data=body,
                files=files,
                headers=self.headers,
                verify=self.verify,
                timeout=self.timeout,
            )
        except SSLError as ex:  # Before ConnectionError, because it extends it
            raise RekonoException(
                "TLS verification failed, use --no-verify to disable it"
            ) from ex
        except (ConnectionError, Timeout, RetryError) as ex:
            raise RekonoException("Rekono isn't reachable") from ex
        except RequestException as ex:
            raise RekonoException(f"Request to Rekono failed: {ex}") from ex
        if response.status_code == 401:
            raise AuthenticationError(response)
        elif response.status_code == 403:
            raise AuthorizationError(response)
        elif response.status_code >= 400:
            raise ApiError(response)
        return response

    def get(
        self,
        endpoint: str,
        parameters: dict[str, Any] | None = None,
        pagination: bool = False,
    ) -> list[Response] | Response:
        """Perform a GET request to the Rekono API.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix.
            parameters: Query parameters to send. With pagination, the "limit" one is
                used as page size.
            pagination: Request all the pages instead of only the first one.

        Returns:
            One response per page if pagination is enabled, even if there is only one
            page. Otherwise, the response itself.

        Raises:
            AuthenticationError: The API token is missing or invalid.
            AuthorizationError: The user doesn't have the required permissions.
            ApiError: The API returned any other error status.
            RekonoException: The request failed because the TLS verification failed,
                the server can't be reached or doesn't respond, or it kept returning
                throttling or server errors after all the retries.
        """
        if not pagination:
            return self._request(self.session.get, endpoint, parameters=parameters)
        page = 1
        received = 0
        responses = []
        while True:
            response = self._request(
                self.session.get,
                endpoint,
                parameters={"limit": 100, **(parameters or {}), "page": page},
            )
            responses.append(response)
            body = response.json()
            if not body or "count" not in body or "results" not in body:
                break
            new_items = len(body["results"])
            received += new_items
            if not new_items or received >= body["count"]:
                break
            page += 1
        return responses

    def post(
        self, endpoint: str, body: str | None = None, filepath: Path | None = None
    ) -> Response:
        """Perform a POST request to the Rekono API.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix.
            body: JSON body. If there is a file, its fields are sent as form data.
            filepath: File to upload. It's ignored if it isn't an existing file.

        Returns:
            The API response, whose status is never an error.

        Raises:
            AuthenticationError: The API token is missing or invalid.
            AuthorizationError: The user doesn't have the required permissions.
            ApiError: The API returned any other error status.
            RekonoException: The request failed because the TLS verification failed,
                or the server can't be reached or doesn't respond.
        """
        if filepath and filepath.is_file():
            with filepath.open("rb") as file:
                return self._request(
                    self.session.post,
                    endpoint,
                    body=json.loads(body) if body else None,
                    files={"file": file},
                )
        return self._request(self.session.post, endpoint, body=body)

    def put(self, endpoint: str, body: str | None = None) -> Response:
        """Perform a PUT request to the Rekono API.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix.
            body: JSON body.

        Returns:
            The API response, whose status is never an error.

        Raises:
            AuthenticationError: The API token is missing or invalid.
            AuthorizationError: The user doesn't have the required permissions.
            ApiError: The API returned any other error status.
            RekonoException: The request failed because the TLS verification failed,
                the server can't be reached or doesn't respond, or it kept returning
                throttling or server errors after all the retries.
        """
        return self._request(self.session.put, endpoint, body=body)

    def delete(self, endpoint: str) -> Response:
        """Perform a DELETE request to the Rekono API.

        Args:
            endpoint: Endpoint to call, with or without the /api/ prefix.

        Returns:
            The API response, whose status is never an error.

        Raises:
            AuthenticationError: The API token is missing or invalid.
            AuthorizationError: The user doesn't have the required permissions.
            ApiError: The API returned any other error status.
            RekonoException: The request failed because the TLS verification failed,
                the server can't be reached or doesn't respond, or it kept returning
                throttling or server errors after all the retries.
        """
        return self._request(self.session.delete, endpoint)
