from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogDriver(str, Enum):
    """The log driver to use for the container. For tasks on Fargate, the supported log drivers are awslogs, splunk, and
    awsfirelens. For tasks hosted on Amazon EC2 instances, the supported log drivers are awslogs, fluentd, gelf,
    json-file, journald, syslog, splunk, and awsfirelens. For tasks on Amazon ECS Managed Instances, the supported log
    drivers are awslogs, splunk, awsfirelens, and json-file. For more information about using the awslogs log driver,
    see Send Amazon ECS logs to CloudWatch in the Amazon Elastic Container Service Developer Guide. For more information
    about using the awsfirelens log"""

    JSON_FILE = "json-file"
    SYSLOG = "syslog"
    JOURNALD = "journald"
    GELF = "gelf"
    FLUENTD = "fluentd"
    AWSLOGS = "awslogs"
    SPLUNK = "splunk"
    AWSFIRELENS = "awsfirelens"

    __str__ = str.__str__


LogDriverOrStr: TypeAlias = Annotated[LogDriver | str, open_enum_validator(LogDriver)]
