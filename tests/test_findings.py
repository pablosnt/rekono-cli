"""Test findings CLI command."""

from datetime import datetime
from typing import Any, ClassVar

from tests.framework import CliCase, RekonoCommandTest
from tests.mock import ENTITIES, response

DATE = datetime(2030, 1, 1).astimezone().isoformat()


def findings_tests(command: str, filters: str, data: dict[str, Any]) -> list[CliCase]:
    return [
        CliCase(f"{command} get 1", request=f"GET /api/{command}/1/"),
        CliCase(f"{command} get", request=f"GET /api/{command}/", output=ENTITIES),
        CliCase(
            f"{command} get {filters}",
            request=f"GET /api/{command}/",
            data=data,
            output=ENTITIES,
        ),
        CliCase(
            f"{command} get --project 1 --target 2 --task 3 --tool 4 --execution 5 --executor 6 --not-fixed --from-tools --fixed-after 2030-01-01 --fixed-before 2030-01-01",
            request=f"GET /api/{command}/",
            data={
                "project": 1,
                "target": 2,
                "task": 3,
                "tool": 4,
                "executions": 5,
                "executor": 6,
                "is_fixed": False,
                "created_from_user_input": False,
                "fixed_date__gte": DATE,
                "fixed_date__lte": DATE,
            },
            output=ENTITIES,
        ),
        CliCase(
            f"{command} fix 1",
            request=f"POST /api/{command}/1/fix/",
            output=[],
            responses=[response(status=201)],
        ),
        CliCase(
            f"{command} unfix 1", request=f"DELETE /api/{command}/1/fix/", output=[]
        ),
    ]


def triage_findings_tests(
    command: str, filters: str, data: dict[str, Any]
) -> list[CliCase]:
    return [
        *findings_tests(command, filters, data),
        CliCase(
            f"{command} get --triage-status Untriaged --triage-by 1 --triage-after 2030-01-01 --triage-before 2030-01-01",
            request=f"GET /api/{command}/",
            data={
                "triage_status": "Untriaged",
                "triage_by": 1,
                "triage_date__gte": DATE,
                "triage_date__lte": DATE,
            },
            output=ENTITIES,
        ),
        CliCase(
            f"{command} triage 1 --status 'False Positive' --comment test",
            request=f"PUT /api/{command}/1/",
            data={"triage_status": "False Positive", "triage_comment": "test"},
        ),
    ]


class OSINTTest(RekonoCommandTest):
    """Test "osint" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = [
        *triage_findings_tests(
            "osint",
            "--data rekono --type Domain --source crt",
            {
                "data__icontains": "rekono",
                "data_type": "Domain",
                "source__icontains": "crt",
            },
        ),
        CliCase("osint target 1", request="POST /api/osint/1/target/"),
    ]


class HostsTest(RekonoCommandTest):
    """Test "hosts" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = findings_tests(
        "hosts",
        "--ip 10.10 --domain rekono --os ubuntu --os-type Linux --country Spain --city Madrid",
        {
            "ip__icontains": "10.10",
            "domain__icontains": "rekono",
            "os__icontains": "ubuntu",
            "os_type": "Linux",
            "country__icontains": "Spain",
            "city__icontains": "Madrid",
        },
    )


class PortsTest(RekonoCommandTest):
    """Test "ports" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = findings_tests(
        "ports",
        "--host 1 --port 443 --protocol TCP --service http --status Open",
        {
            "host": 1,
            "port": 443,
            "protocol__iexact": "TCP",
            "service__icontains": "http",
            "status": "Open",
        },
    )


class PathsTest(RekonoCommandTest):
    """Test "paths" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = findings_tests(
        "paths",
        "--host 1 --port 2 --path admin --type Endpoint --status 200",
        {
            "host": 1,
            "port": 2,
            "path__icontains": "admin",
            "type": "Endpoint",
            "status": 200,
        },
    )


class TechnologiesTest(RekonoCommandTest):
    """Test "technologies" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = findings_tests(
        "technologies",
        "--host 1 --port 2 --name wordpress --version 6",
        {
            "host": 1,
            "port": 2,
            "name__icontains": "wordpress",
            "version__icontains": "6",
        },
    )


class CredentialsTest(RekonoCommandTest):
    """Test "credentials" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = triage_findings_tests(
        "credentials",
        "--host 1 --port 2 --technology 3 --email rekono --username root",
        {
            "host": 1,
            "port": 2,
            "technology": 3,
            "email__icontains": "rekono",
            "username__icontains": "root",
        },
    )


class VulnerabilitiesTest(RekonoCommandTest):
    """Test "vulnerabilities" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = triage_findings_tests(
        "vulnerabilities",
        "--host 1 --port 2 --technology 3 --name xss --severity Critical --cve CVE-1 --cwe CWE-79 --euvd EUVD-1 --ghsa GHSA-1 --osv OSV-1 --min-cvss 7.5 --max-cvss 9 --min-epss 0.1 --max-epss 0.9 --trending",
        {
            "host": 1,
            "port": 2,
            "technology": 3,
            "name__icontains": "xss",
            "severity": 5,
            "cve": "CVE-1",
            "cwe": "CWE-79",
            "euvd_id": "EUVD-1",
            "ghsa_id": "GHSA-1",
            "osv_generic_id": "OSV-1",
            "cvss_base_score__gte": 7.5,
            "cvss_base_score__lte": 9.0,
            "epss_score__gte": 0.1,
            "epss_score__lte": 0.9,
            "trending": True,
        },
    )


class ExploitsTest(RekonoCommandTest):
    """Test "exploits" CLI command."""

    unit_tests: ClassVar[list[CliCase]] = triage_findings_tests(
        "exploits",
        "--host 1 --port 2 --technology 3 --title rce --reference http --edb 4 --vulnerability 5",
        {
            "host": 1,
            "port": 2,
            "technology": 3,
            "title__icontains": "rce",
            "reference__icontains": "http",
            "edb_id": 4,
            "vulnerability": 5,
        },
    )
