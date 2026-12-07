from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedScalableTarget(str, Enum):
    """The status of the scalable target."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedScalableTargetOrStr: TypeAlias = Annotated[
    StatusManagedScalableTarget | str, open_enum_validator(StatusManagedScalableTarget)
]
