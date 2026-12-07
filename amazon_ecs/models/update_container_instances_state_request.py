from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_container_instances_state_request import StatusUpdateContainerInstancesStateRequestOrStr


class UpdateContainerInstancesStateRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instance to update. If
    you do not specify a cluster, the default cluster is assumed."""

    container_instances: list[str] = Field(alias="containerInstances")
    """A list of up to 10 container instance IDs or full ARN entries."""

    status: StatusUpdateContainerInstancesStateRequestOrStr
    """The container instance state to update the container instance with. The only valid values for this action are
    ACTIVE and DRAINING. A container instance can only be updated to DRAINING status once it has reached an ACTIVE
    state. If a container instance is in REGISTERING, DEREGISTERING, or REGISTRATION_FAILED state you can describe the
    container instance but can't update the container instance state."""


class UpdateContainerInstancesStateRequestDict(TypedDict):
    cluster: NotRequired[str]
    container_instances: list[str]
    status: StatusUpdateContainerInstancesStateRequestOrStr
