"""Definition of CLI options used to filter entities by multiple commands."""

from collections.abc import Callable

import click

from rekono.client.enums import TriageStatus
from rekono.framework.types import IsoDateTime

# Text search
search_filter: Callable = click.option(
    "--search", "search", type=str, help="Search by text"
)

# Order of the results
ordering_filter: Callable = click.option(
    "--order-by",
    "ordering",
    type=str,
    help='Field to sort by. Use "-" as prefix for descending order',
)

# Filter by project
project_filter: Callable = click.option(
    "--project", "project", type=int, help="Filter by project ID"
)

# Filter by target
target_filter: Callable = click.option(
    "--target", "target", type=int, help="Filter by target ID"
)

# Filter by target port
target_port_filter: Callable = click.option(
    "--target-port", "target_port", type=int, help="Filter by target port ID"
)

# Filter by task
task_filter: Callable = click.option(
    "--task", "task", type=int, help="Filter by task ID"
)

# Filter by process
process_filter: Callable = click.option(
    "--process", "process", type=int, help="Filter by process ID"
)

# Filter by configuration
configuration_filter: Callable = click.option(
    "--configuration", "configuration", type=int, help="Filter by configuration ID"
)

# Filter by tool
tool_filter: Callable = click.option(
    "--tool", "tool", type=int, help="Filter by tool ID"
)

# Filter by user
user_filter: Callable = click.option(
    "--user", "user", type=int, help="Filter by user ID"
)

# Filter by host
host_filter: Callable = click.option(
    "--host", "host", type=int, help="Filter by host ID"
)

# Filter by port
port_filter: Callable = click.option(
    "--port", "port", type=int, help="Filter by port ID"
)

# Filter by technology
technology_filter: Callable = click.option(
    "--technology", "technology", type=int, help="Filter by technology ID"
)

# Filter by tag
tag_filter: Callable = click.option("--tag", "tag", type=str, help="Filter by tag")

# Filter by fix status
fixed_filter: Callable = click.option(
    "--fixed/--not-fixed",
    "is_fixed",
    default=None,
    help="Filter by findings that are fixed or not",
)

# Filter by triage status
triage_filter: Callable = click.option(
    "--triage-status",
    "triage_status",
    type=click.Choice([t.value for t in TriageStatus]),
    help="Filter by triage status",
)

# Filter by execution
execution_filter: Callable = click.option(
    "--execution", "executions", type=int, help="Filter by execution ID"
)

# Filter by user that executed the task
executor_filter: Callable = click.option(
    "--executor",
    "executor",
    type=int,
    help="Filter by ID of the user that executed the task",
)

# Filter by origin of the finding
user_input_filter: Callable = click.option(
    "--from-user-input/--from-tools",
    "created_from_user_input",
    default=None,
    help="Filter by findings created from user input or detected by tools",
)

# Filter by minimum fix date
fixed_after_filter: Callable = click.option(
    "--fixed-after",
    "fixed_date__gte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings fixed since this date",
)

# Filter by maximum fix date
fixed_before_filter: Callable = click.option(
    "--fixed-before",
    "fixed_date__lte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings fixed before this date",
)

# Filter by user that triaged the finding
triage_user_filter: Callable = click.option(
    "--triage-by",
    "triage_by",
    type=int,
    help="Filter by ID of the user that triaged the finding",
)

# Filter by minimum triage date
triage_after_filter: Callable = click.option(
    "--triage-after",
    "triage_date__gte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings triaged since this date",
)

# Filter by maximum triage date
triage_before_filter: Callable = click.option(
    "--triage-before",
    "triage_date__lte",
    type=IsoDateTime(),
    metavar="DATE",
    help="Filter by findings triaged before this date",
)
