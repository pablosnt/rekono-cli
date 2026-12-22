"""Main Rekono CLI executable, where all the commands are registered."""

import click

from rekono import VERSION
from rekono.commands.alerts import alerts
from rekono.commands.api import api
from rekono.commands.authentications import authentications
from rekono.commands.configurations import configurations
from rekono.commands.executions import executions
from rekono.commands.findings.credentials import credentials
from rekono.commands.findings.exploits import exploits
from rekono.commands.findings.hosts import hosts
from rekono.commands.findings.osint import osint
from rekono.commands.findings.paths import paths
from rekono.commands.findings.ports import ports
from rekono.commands.findings.technologies import technologies
from rekono.commands.findings.vulnerabilities import vulnerabilities
from rekono.commands.http_headers import http_headers
from rekono.commands.input_parameters import input_technologies, input_vulnerabilities
from rekono.commands.integrations import integrations
from rekono.commands.notes import notes
from rekono.commands.processes import processes
from rekono.commands.profile import profile
from rekono.commands.projects import projects
from rekono.commands.reports import reports
from rekono.commands.settings import monitor, settings
from rekono.commands.steps import steps
from rekono.commands.target_denylist import target_denylist
from rekono.commands.target_ports import target_ports
from rekono.commands.targets import targets
from rekono.commands.tasks import tasks
from rekono.commands.tools import tools
from rekono.commands.users import users
from rekono.commands.version import version
from rekono.commands.wordlists import wordlists


@click.group()
@click.version_option(version=VERSION, message="%(version)s")
def rekono():
    """Rekono CLI."""


rekono.add_command(alerts)
rekono.add_command(api)
rekono.add_command(authentications)
rekono.add_command(configurations)
rekono.add_command(credentials)
rekono.add_command(executions)
rekono.add_command(exploits)
rekono.add_command(hosts)
rekono.add_command(http_headers)
rekono.add_command(input_technologies)
rekono.add_command(input_vulnerabilities)
rekono.add_command(integrations)
rekono.add_command(monitor)
rekono.add_command(notes)
rekono.add_command(osint)
rekono.add_command(paths)
rekono.add_command(ports)
rekono.add_command(processes)
rekono.add_command(profile)
rekono.add_command(projects)
rekono.add_command(reports)
rekono.add_command(settings)
rekono.add_command(steps)
rekono.add_command(target_denylist)
rekono.add_command(target_ports)
rekono.add_command(targets)
rekono.add_command(tasks)
rekono.add_command(technologies)
rekono.add_command(tools)
rekono.add_command(users)
rekono.add_command(version)
rekono.add_command(vulnerabilities)
rekono.add_command(wordlists)


if __name__ == "__main__":
    rekono()
