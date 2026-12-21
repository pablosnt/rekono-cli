"""Rekono enums."""

from enum import Enum


class AuthenticationType(Enum):
    """Supported authentication types."""

    BASIC = "Basic"
    BEARER = "Bearer"
    COOKIE = "Cookie"
    DIGEST = "Digest"
    JWT = "JWT"
    NTLM = "NTLM"
    TOKEN = "Token"  # nosec


class UserRole(Enum):
    """User role names."""

    ADMIN = "Admin"
    AUDITOR = "Auditor"
    READER = "Reader"


class IntensityRank(Enum):
    """Intensity ranks."""

    SNEAKY = "Sneaky"
    LOW = "Low"
    NORMAL = "Normal"
    HARD = "Hard"
    INSANE = "Insane"


class TimeUnit(Enum):
    """Time units supported for Task scheduling and repeating configuration."""

    MINUTES = "Minutes"
    HOURS = "Hours"
    DAYS = "Days"
    WEEKS = "Weeks"


class WordlistType(Enum):
    """Wordlist type names."""

    ENDPOINT = "Endpoint"
    SUBDOMAIN = "Subdomain"


class AlertItem(Enum):
    """Items that can trigger an alert."""

    OSINT = "OSINT"
    HOST = "Host"
    OPEN_PORT = "Open Port"
    SERVICE = "Service"
    TECHNOLOGY = "Technology"
    CREDENTIAL = "Credential"
    VULNERABILITY = "Vulnerability"
    CVE = "CVE"
    TRENDING_CVE = "Trending CVE"


class FindingType(Enum):
    """Finding types that can be included in reports."""

    OSINT = "OSINT"
    HOST = "Host"
    PORT = "Port"
    PATH = "Path"
    TECHNOLOGY = "Technology"
    CREDENTIAL = "Credential"
    VULNERABILITY = "Vulnerability"
    EXPLOIT = "Exploit"


class OSINTDataType(Enum):
    """OSINT data types."""

    IP = "IP"
    DOMAIN = "Domain"
    VHOST = "VHOST"
    URL = "URL"
    EMAIL = "Email"
    ASN = "ASN"
    USERNAME = "Username"
    PASSWORD = "Password"  # nosec


class HostOS(Enum):
    """Operating systems of the hosts."""

    LINUX = "Linux"
    WINDOWS = "Windows"
    MACOS = "MacOS"
    IOS = "iOS"
    ANDROID = "Android"
    SOLARIS = "Solaris"
    FREEBSD = "FreeBSD"
    OTHER = "Other"


class PortStatus(Enum):
    """Port statuses."""

    OPEN = "Open"
    OPEN_FILTERED = "Open - Filtered"
    FILTERED = "Filtered"
    CLOSED = "Closed"
    CLOSED_FILTERED = "Closed - Filtered"


class TransportProtocol(Enum):
    """Transport protocols of the ports."""

    TCP = "TCP"
    UDP = "UDP"


class PathType(Enum):
    """Path types."""

    ENDPOINT = "Endpoint"
    SHARE = "Share"


class Severity(Enum):
    """Severities of the vulnerabilities, from the lowest to the highest."""

    INFO = "Info"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class TriageStatus(Enum):
    """Triage statuses of the findings."""

    FALSE_POSITIVE = "False Positive"
    TRUE_POSITIVE = "True Positive"
    WONT_FIX = "Won't Fix"
    UNTRIAGED = "Untriaged"


class ExecutionStatus(Enum):
    """Execution statuses."""

    REQUESTED = "Requested"
    SKIPPED = "Skipped"
    RUNNING = "Running"
    CANCELLED = "Cancelled"
    ERROR = "Error"
    COMPLETED = "Completed"


class TargetType(Enum):
    """Target types."""

    PRIVATE_IP = "Private IP"
    PUBLIC_IP = "Public IP"
    NETWORK = "Network"
    IP_RANGE = "IP range"
    DOMAIN = "Domain"


class ReportFormat(Enum):
    """Report formats."""

    PDF = "pdf"
    JSON = "json"
    XML = "xml"


class ReportStatus(Enum):
    """Report statuses."""

    PENDING = "Pending"
    READY = "Ready"
    ERROR = "Error"


class NotificationScope(Enum):
    """Scope of the notifications received by the users."""

    ONLY_ALERTS = "Only alerts"
    ONLY_MY_EXECUTIONS = "Only my executions"
    ALL_EXECUTIONS = "All executions"
