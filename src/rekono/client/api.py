"""HTTP client for the Rekono API."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import requests
import urllib3
from requests.adapters import HTTPAdapter, Retry
from requests.exceptions import ConnectionError, ConnectTimeout, RetryError
from requests.models import Response

from rekono.client.exceptions import AuthenticationError, AuthorizationError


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
            requests.HTTPError: The API returned any other error status.
            requests.exceptions.RetryError: The API kept returning throttling or
                server errors after all the retries. For POST requests, that aren't
                retried in this case, it's an HTTPError.
            requests.ConnectionError: The server can't be reached or doesn't respond.
            requests.ReadTimeout: The server doesn't respond in time to a POST
                request.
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
        except (ConnectionError, RetryError, ConnectTimeout):
            # Try it once more after exhausting the retries of the session
            for file in (files or {}).values():
                file.seek(0)  # The first attempt has already read the files
            response = method(
                url,
                params=parameters,
                data=body,
                files=files,
                headers=self.headers,
                verify=self.verify,
                timeout=self.timeout,
            )
        if response.status_code == 401:
            raise AuthenticationError(response)
        elif response.status_code == 403:
            raise AuthorizationError(response)
        else:
            response.raise_for_status()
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
            parameters: Query parameters to send.
            pagination: Request all the pages instead of only the first one.

        Returns:
            One response per page if pagination is enabled, even if there is only one
            page. Otherwise, the response itself.

        Raises:
            AuthenticationError: The API token is missing or invalid.
            AuthorizationError: The user doesn't have the required permissions.
            requests.HTTPError: The API returned any other client error.
            requests.exceptions.RetryError: The API kept returning throttling or
                server errors after all the retries.
            requests.ConnectionError: The server can't be reached or doesn't respond.
        """
        if not pagination:
            return self._request(self.session.get, endpoint, parameters=parameters)
        page = 1
        limit = 100  # The API allows up to 1000
        responses = []
        while True:
            response = self._request(
                self.session.get,
                endpoint,
                parameters={**(parameters or {}), "page": page, "limit": limit},
            )
            responses.append(response)
            body = response.json()
            if not body or "count" not in body or page * limit >= body["count"]:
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
            requests.HTTPError: The API returned any other error status.
            requests.ConnectionError: The server can't be reached.
            requests.ReadTimeout: The server doesn't respond in time.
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
            requests.HTTPError: The API returned any other client error.
            requests.exceptions.RetryError: The API kept returning throttling or
                server errors after all the retries.
            requests.ConnectionError: The server can't be reached or doesn't respond.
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
            requests.HTTPError: The API returned any other client error.
            requests.exceptions.RetryError: The API kept returning throttling or
                server errors after all the retries.
            requests.ConnectionError: The server can't be reached or doesn't respond.
        """
        return self._request(self.session.delete, endpoint)
