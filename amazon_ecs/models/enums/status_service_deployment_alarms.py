from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusServiceDeploymentAlarms(str, Enum):
    """The status of the alarms check. Amazon ECS is not using alarms for service deployment failures when the status is
    DISABLED."""

    TRIGGERED = "TRIGGERED"
    MONITORING = "MONITORING"
    MONITORING_COMPLETE = "MONITORING_COMPLETE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusServiceDeploymentAlarmsOrStr: TypeAlias = Annotated[
    StatusServiceDeploymentAlarms | str, open_enum_validator(StatusServiceDeploymentAlarms)
]
