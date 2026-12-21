"""CLI command to manage technologies and vulnerabilities used as task inputs."""

from collections.abc import Callable
from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.filters import project_filter, target_filter


class InputParametersCommand(EntityCommand):
    """CLI command to manage input parameters."""

    supported_commands: ClassVar[list[str]] = ["get", "create"]  # CLI commands
    # Options to filter entities
    filter_options: ClassVar[list[Callable]] = [
        *EntityCommand.filter_options,
        project_filter,
        target_filter,
    ]


class InputTechnologiesCommand(InputParametersCommand):
    """CLI command to manage InputTechnology entities."""

    endpoint = "/api/parameters/technologies/"
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all input technologies or one if ID is provided",
        "create": "Create input technology",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option(
            "-n", "--name", "name", type=str, required=True, help="Technology name"
        ),
        click.option("-v", "--version", "version", type=str, help="Technology version"),
    ]


class InputVulnerabilitiesCommand(InputParametersCommand):
    """CLI command to manage InputVulnerability entities."""

    endpoint = "/api/parameters/vulnerabilities/"
    # Help messages for each command
    help_messages: ClassVar[dict[str, str]] = {
        "get": "Get all input vulnerabilities or one if ID is provided",
        "create": "Create input vulnerability",
    }
    # Specific options for post and put
    write_options: ClassVar[list[Callable]] = [
        click.option("--cve", "cve", type=str, required=True, help="Vulnerability CVE"),
    ]


@click.group("input-technologies", cls=InputTechnologiesCommand)
def input_technologies():
    """Manage technologies used as task inputs."""


@click.group("input-vulnerabilities", cls=InputVulnerabilitiesCommand)
def input_vulnerabilities():
    """Manage vulnerabilities used as task inputs."""
