"""Test "profile" CLI command."""

from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest


class ProfileTest(RekonoCommandTest):
    """Test "profile" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("profile get", request="GET /api/profile/"),
        CliCase(
            "profile update --email user@rekono.dev --first-name a --last-name b --notification-scope 'Only alerts' --no-email-notifications --telegram-notifications",
            request="PUT /api/profile/",
            data={
                "email": "user@rekono.dev",
                "first_name": "a",
                "last_name": "b",
                "notification_scope": "Only alerts",
                "email_notifications": False,
                "telegram_notifications": True,
            },
        ),
        CliCase(
            "profile telegram",
            request="POST /api/telegram/link/",
            data={"otp": "secret"},
            input="secret\n",
            prompts="Telegram token: \n",
        ),
    ]
