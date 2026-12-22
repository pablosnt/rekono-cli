"""Click options to filter entities, shared by multiple commands.

The name of each option is the query parameter that is sent to the API.
"""

from collections.abc import Callable

import click

from rekono.client.enums import TriageStatus
from rekono.framework.types import IsoDateTime

search_filter: Callable = click.option(
    "--search", "search", type=str, help="Search by text"
)

ordering_filter: Callable = click.option(
    "--order-by",
    "ordering",
    type=str,
    help='Field to sort by. Use "-" as prefix for descending order',
)

project_filter: Callable = click.option(
    "--project", "project", type=int, help="Filter by project ID"
)

target_filter: Callable = click.option(
    "--target", "target", type=int, help="Filter by target ID"
)

target_port_filter: Callable = click.option(
    "--target-port", "target_port", type=int, help="Filter by target port ID"
)

task_filter: Callable = click.option(
    "--task", "task", type=int, help="Filter by task ID"
)

process_filter: Callable = click.option(
    "--process", "process", type=int, help="Filter by process ID"
)

configuration_filter: Callable = click.option(
    "--configuration", "configuration", type=int, help="Filter by configuration ID"
)

tool_filter: Callable = click.option(
    "--tool", "tool", type=int, help="Filter by tool ID"
)

user_filter: Callable = click.option(
    "--user", "user", type=int, help="Filter by user ID"
)

host_filter: Callable = click.option(
    "--host", "host", type=int, help="Filter by host ID"
)

port_filter: Callable = click.option(
    "--port", "port", type=int, help="Filter by port ID"
)

technology_filter: Callable = click.option(
    "--technology", "technology", type=int, help="Filter by technology ID"
)

tag_filter: Callable = click.option("--tag", "tag", type=str, help="Filter by tag")

fixed_filter: Callable = click.option(
    "--fixed/--not-fixed",
    "is_fixed",
    default=None,
    help="Filter by findings that are fixed or not",
)

triage_filter: Callable = click.option(
    "--triage-status",
    "triage_status",
    type=click.Choice([t.value for t in TriageStatus]),
    help="Filter by triage status",
)

execution_filter: Callable = click.option(
    "--execution", "executions", type=int, help="Filter by execution ID"
)

executor_filter: Callable = click.option(
    "--executor",
    "executor",
    type=int,
    help="Filter by ID of the user that executed the task",
)

user_input_filter: Callable = click.option(
    "--from-user-input/--from-tools",
    "created_from_user_input",
    default=None,
    help="Filter by findings created from user input or detected by tools",
)

fixed_after_filter: Callable = click.option(
    "--fixed-after",
    "fixed_date__gte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings fixed since this date",
)

fixed_before_filter: Callable = click.option(
    "--fixed-before",
    "fixed_date__lte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings fixed before this date",
)

triage_user_filter: Callable = click.option(
    "--triage-by",
    "triage_by",
    type=int,
    help="Filter by ID of the user that triaged the finding",
)

triage_after_filter: Callable = click.option(
    "--triage-after",
    "triage_date__gte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings triaged since this date",
)

triage_before_filter: Callable = click.option(
    "--triage-before",
    "triage_date__lte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings triaged before this date",
)
