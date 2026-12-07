from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateContainerAgentRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that your container instance is running on. If
    you do not specify a cluster, the default cluster is assumed."""

    container_instance: str = Field(alias="containerInstance")
    """The container instance ID or full ARN entries for the container instance where you would like to update the
    Amazon ECS container agent."""


class UpdateContainerAgentRequestDict(TypedDict):
    cluster: NotRequired[str]
    container_instance: str
