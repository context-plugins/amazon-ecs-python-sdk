from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedListener(str, Enum):
    """The status of the load balancer listener."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedListenerOrStr: TypeAlias = Annotated[
    StatusManagedListener | str, open_enum_validator(StatusManagedListener)
]
