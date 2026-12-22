"""Test "tasks" CLI command."""

from datetime import datetime
from typing import ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES


class TasksTest(RekonoCommandTest):
    """Test "tasks" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        CliCase("tasks get 1", request="GET /api/tasks/1/"),
        CliCase("tasks get", request="GET /api/tasks/", output=ENTITIES),
        CliCase(
            "tasks get --project 1 --target 2 --process 3 --configuration 4 --tool 5 --intensity Hard",
            request="GET /api/tasks/",
            data={
                "project": 1,
                "target": 2,
                "process": 3,
                "configuration": 4,
                "tool": 5,
                "intensity": 4,
            },
            output=ENTITIES,
        ),
        CliCase(
            "tasks create --target 1 --process 2",
            request="POST /api/tasks/",
            data={
                "target_id": 1,
                "process_id": 2,
                "intensity": "Normal",
                "wordlists": [],
                "input_technologies": [],
                "input_vulnerabilities": [],
            },
        ),
        CliCase(
            "tasks create --target 1 --configuration 2 --target-port 3 --intensity Low --scheduled-at '2000-01-01 01:00:00' --repeat-in 5 --repeat-time-unit Days --wordlist 4 --wordlist 5 --input-technology 6 --input-vulnerability 7",
            request="POST /api/tasks/",
            data={
                "target_id": 1,
                "configuration_id": 2,
                "target_port_id": 3,
                "intensity": "Low",
                "scheduled_at": datetime(2000, 1, 1, 1).astimezone().isoformat(),
                "repeat_in": 5,
                "repeat_time_unit": "Days",
                "wordlists": [4, 5],
                "input_technologies": [6],
                "input_vulnerabilities": [7],
            },
        ),
        CliCase("tasks cancel 1", request="DELETE /api/tasks/1/", output=[]),
        CliCase("tasks repeat 1", request="POST /api/tasks/1/repeat/"),
    ]
