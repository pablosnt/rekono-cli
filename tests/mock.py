"""Rekono API client mock."""

import json
from typing import Any

from requests.models import Request, Response
from requests.structures import CaseInsensitiveDict

URL = "https://rekono.test"
ENTITY = {"id": 1, "name": "rekono", "description": "test"}
ENTITIES = [ENTITY, ENTITY, ENTITY]


def to_json(content: Any) -> str:
    return json.dumps(content, ensure_ascii=True, indent=4)


def response(content: Any = None, status: int = 200) -> Response:
    result = Response()
    result.status_code = status
    result.headers = CaseInsensitiveDict({"Header": "Value"})
    result._content = b"" if content is None else to_json(content).encode()
    return result


def api(
    method: str, url: str, params: dict[str, Any] | None = None, **kwargs: Any
) -> Response:
    if method == "DELETE":
        result = response(status=204)
    elif method == "POST":
        result = response(ENTITY, 201)
    elif "page" in (params or {}) or "limit" in (params or {}):
        result = response({"count": len(ENTITIES), "results": ENTITIES})
    else:
        result = response(ENTITY)
    result.request = Request(method, url).prepare()
    return result
