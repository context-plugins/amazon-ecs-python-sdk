from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateContainerInstancesStateRequest(str, Enum):
    """The container instance state to update the container instance with. The only valid values for this action are
    ACTIVE and DRAINING. A container instance can only be updated to DRAINING status once it has reached an ACTIVE
    state. If a container instance is in REGISTERING, DEREGISTERING, or REGISTRATION_FAILED state you can describe the
    container instance but can't update the container instance state."""

    ACTIVE = "ACTIVE"
    DRAINING = "DRAINING"
    REGISTERING = "REGISTERING"
    DEREGISTERING = "DEREGISTERING"
    REGISTRATION_FAILED = "REGISTRATION_FAILED"

    __str__ = str.__str__


StatusUpdateContainerInstancesStateRequestOrStr: TypeAlias = Annotated[
    StatusUpdateContainerInstancesStateRequest | str, open_enum_validator(StatusUpdateContainerInstancesStateRequest)
]
