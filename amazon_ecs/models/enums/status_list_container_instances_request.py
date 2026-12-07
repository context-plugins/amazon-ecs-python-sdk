from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListContainerInstancesRequest(str, Enum):
    """Filters the container instances by status. For example, if you specify the DRAINING status, the results include
    only container instances that have been set to DRAINING using UpdateContainerInstancesState. If you don't specify
    this parameter, the The default is to include container instances set to all states other than INACTIVE."""

    ACTIVE = "ACTIVE"
    DRAINING = "DRAINING"
    REGISTERING = "REGISTERING"
    DEREGISTERING = "DEREGISTERING"
    REGISTRATION_FAILED = "REGISTRATION_FAILED"

    __str__ = str.__str__


StatusListContainerInstancesRequestOrStr: TypeAlias = Annotated[
    StatusListContainerInstancesRequest | str, open_enum_validator(StatusListContainerInstancesRequest)
]
