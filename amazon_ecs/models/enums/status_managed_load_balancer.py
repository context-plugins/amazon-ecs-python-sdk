from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedLoadBalancer(str, Enum):
    """The status of the load balancer."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedLoadBalancerOrStr: TypeAlias = Annotated[
    StatusManagedLoadBalancer | str, open_enum_validator(StatusManagedLoadBalancer)
]
