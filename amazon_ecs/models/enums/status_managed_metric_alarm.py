from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedMetricAlarm(str, Enum):
    """The status of the CloudWatch metric alarm."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedMetricAlarmOrStr: TypeAlias = Annotated[
    StatusManagedMetricAlarm | str, open_enum_validator(StatusManagedMetricAlarm)
]
