from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedListenerRule(str, Enum):
    """The status of the load balancer listener rule."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedListenerRuleOrStr: TypeAlias = Annotated[
    StatusManagedListenerRule | str, open_enum_validator(StatusManagedListenerRule)
]
