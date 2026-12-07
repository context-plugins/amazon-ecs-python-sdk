from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedSecurityGroup(str, Enum):
    """The status of the security group."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedSecurityGroupOrStr: TypeAlias = Annotated[
    StatusManagedSecurityGroup | str, open_enum_validator(StatusManagedSecurityGroup)
]
