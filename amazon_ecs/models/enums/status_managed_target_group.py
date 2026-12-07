from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedTargetGroup(str, Enum):
    """The status of the target group."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedTargetGroupOrStr: TypeAlias = Annotated[
    StatusManagedTargetGroup | str, open_enum_validator(StatusManagedTargetGroup)
]
