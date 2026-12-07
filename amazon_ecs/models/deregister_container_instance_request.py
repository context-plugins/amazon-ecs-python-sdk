from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeregisterContainerInstanceRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instance to deregister.
    If you do not specify a cluster, the default cluster is assumed."""

    container_instance: str = Field(alias="containerInstance")
    """The container instance ID or full ARN of the container instance to deregister. For more information about the ARN
    format, see Amazon Resource Name (ARN) in the Amazon ECS Developer Guide."""

    force: Optional[bool] = UNSET
    """Forces the container instance to be deregistered. If you have tasks running on the container instance when you
    deregister it with the force option, these tasks remain running until you terminate the instance or the tasks stop
    through some other means, but they're orphaned (no longer monitored or accounted for by Amazon ECS). If an orphaned
    task on your container instance is part of an Amazon ECS service, then the service scheduler starts another copy of
    that task, on a different container instance if possible. Any containers in orphaned service tasks that are
    registered with a Classic Load Bal"""


class DeregisterContainerInstanceRequestDict(TypedDict):
    cluster: NotRequired[str]
    container_instance: str
    force: NotRequired[bool]
