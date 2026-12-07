from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedLogGroup(str, Enum):
    """The status of the Cloudwatch LogGroup."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedLogGroupOrStr: TypeAlias = Annotated[
    StatusManagedLogGroup | str, open_enum_validator(StatusManagedLogGroup)
]
