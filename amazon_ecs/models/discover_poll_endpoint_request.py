from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiscoverPollEndpointRequest(SdkBaseModel):
    container_instance: Optional[str] = Field(default=UNSET, alias="containerInstance")
    """The container instance ID or full ARN of the container instance. For more information about the ARN format, see
    Amazon Resource Name (ARN) in the Amazon ECS Developer Guide."""

    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that the container instance belongs to."""


class DiscoverPollEndpointRequestDict(TypedDict):
    container_instance: NotRequired[str]
    cluster: NotRequired[str]
