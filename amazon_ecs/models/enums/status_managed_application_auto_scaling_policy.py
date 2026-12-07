from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedApplicationAutoScalingPolicy(str, Enum):
    """The status of Application Auto Scaling policy creation."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedApplicationAutoScalingPolicyOrStr: TypeAlias = Annotated[
    StatusManagedApplicationAutoScalingPolicy | str, open_enum_validator(StatusManagedApplicationAutoScalingPolicy)
]
