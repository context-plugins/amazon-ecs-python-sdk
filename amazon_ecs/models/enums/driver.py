from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Driver(str, Enum):
    """The log driver whose log files the volume contains. The only supported value is json-file."""

    JSON_FILE = "json-file"
    SYSLOG = "syslog"
    JOURNALD = "journald"
    GELF = "gelf"
    FLUENTD = "fluentd"
    AWSLOGS = "awslogs"
    SPLUNK = "splunk"
    AWSFIRELENS = "awsfirelens"

    __str__ = str.__str__


DriverOrStr: TypeAlias = Annotated[Driver | str, open_enum_validator(Driver)]
