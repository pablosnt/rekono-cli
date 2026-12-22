"""CLI commands to manage technologies and vulnerabilities used as task inputs."""

from typing import ClassVar

import click

from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import project_filter, target_filter


class InputTechnologiesCommand(EntityCommand):
    """CLI command to manage InputTechnology entities."""

    endpoint = "/api/parameters/technologies/"
    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all input technologies or one if ID is provided",
            [project_filter, target_filter],
        ),
        Subcommand.create(
            "Create input technology",
            [
                click.option(
                    "-n",
                    "--name",
                    "name",
                    type=str,
                    required=True,
                    help="Technology name",
                ),
                click.option(
                    "-v", "--version", "version", type=str, help="Technology version"
                ),
            ],
        ),
    ]


class InputVulnerabilitiesCommand(EntityCommand):
    """CLI command to manage InputVulnerability entities."""

    endpoint = "/api/parameters/vulnerabilities/"
    subcommands: ClassVar[list[Subcommand]] = [
        Subcommand.get(
            "Get all input vulnerabilities or one if ID is provided",
            [project_filter, target_filter],
        ),
        Subcommand.create(
            "Create input vulnerability",
            [
                click.option(
                    "--cve", "cve", type=str, required=True, help="Vulnerability CVE"
                ),
            ],
        ),
    ]


@click.group("input-technologies", cls=InputTechnologiesCommand)
def input_technologies():
    """Manage technologies used as task inputs."""


@click.group("input-vulnerabilities", cls=InputVulnerabilitiesCommand)
def input_vulnerabilities():
    """Manage vulnerabilities used as task inputs."""
