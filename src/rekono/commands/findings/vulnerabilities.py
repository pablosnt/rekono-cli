"""CLI command to manage Vulnerability entities."""

from typing import ClassVar

import click

from rekono.client.enums import Severity
from rekono.commands.findings.base import triage_findings_subcommands
from rekono.framework.commands.entity import EntityCommand
from rekono.framework.commands.subcommand import Subcommand
from rekono.framework.filters import host_filter, port_filter, technology_filter
from rekono.framework.types import PositionChoice


class VulnerabilitiesCommand(EntityCommand):
    """CLI command to manage Vulnerability entities."""

    subcommands: ClassVar[list[Subcommand]] = triage_findings_subcommands(
        [
            host_filter,
            port_filter,
            technology_filter,
            click.option(
                "--name", "name__icontains", type=str, help="Filter by text in the name"
            ),
            click.option(
                "--severity",
                "severity",
                type=PositionChoice([t.value for t in Severity]),
                help="Filter by severity",
            ),
            click.option("--cve", "cve", type=str, help="Filter by CVE"),
            click.option("--cwe", "cwe", type=str, help="Filter by CWE"),
            click.option("--euvd", "euvd_id", type=str, help="Filter by EUVD ID"),
            click.option("--ghsa", "ghsa_id", type=str, help="Filter by GHSA ID"),
            click.option("--osv", "osv_generic_id", type=str, help="Filter by OSV ID"),
            click.option(
                "--min-cvss",
                "cvss_base_score__gte",
                type=click.FloatRange(0, 10),
                help="Filter by minimum CVSS score",
            ),
            click.option(
                "--max-cvss",
                "cvss_base_score__lte",
                type=click.FloatRange(0, 10),
                help="Filter by maximum CVSS score",
            ),
            click.option(
                "--min-epss",
                "epss_score__gte",
                type=float,
                help="Filter by minimum EPSS score",
            ),
            click.option(
                "--max-epss",
                "epss_score__lte",
                type=float,
                help="Filter by maximum EPSS score",
            ),
            click.option(
                "--trending",
                "trending",
                is_flag=True,
                default=None,
                help="Filter by trending CVEs",
            ),
        ]
    )


@click.group("vulnerabilities", cls=VulnerabilitiesCommand)
def vulnerabilities():
    """Manage vulnerabilities."""
