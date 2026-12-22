"""Test "users" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class UsersTest(RekonoCommandTest):
    """Test "users" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("users get 1", request="GET /api/users/1/"),
        CliCase("users get", request="GET /api/users/", output=ENTITIES),
        CliCase(
            "users get --project 1 --role Admin --active",
            request="GET /api/users/",
            data={"project": 1, "role": "Admin", "is_active": True},
            output=ENTITIES,
        ),
        CliCase("users delete 1", request="DELETE /api/users/1/", output=[]),
        CliCase("users enable 1", request="POST /api/users/1/enable/"),
        CliCase(
            "users role 1 --role Auditor",
            request="PUT /api/users/1/",
            data={"role": "Auditor"},
        ),
        CliCase("users role 1", output=None, exit_code=2),
        CliCase(
            "users invite --email user@rekono.dev --role Auditor",
            request="POST /api/users/",
            data={"email": "user@rekono.dev", "role": "Auditor"},
        ),
        CliCase("users invite --email user@rekono.dev", output=None, exit_code=2),
        CliCase("users resend 1", request="POST /api/users/1/resend/"),
    ]
