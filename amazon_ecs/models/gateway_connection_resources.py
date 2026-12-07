from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_connection_alb_resources import GatewayConnectionAlbResources, GatewayConnectionAlbResourcesDict


class GatewayConnectionResources(SdkBaseModel):
    """Exactly one member is set."""

    host_shared_alb: Optional[list[GatewayConnectionAlbResources]] = Field(default=UNSET, alias="hostSharedAlb")
    """The Application Load Balancer resources for a host-based, shared ALB gateway."""


class GatewayConnectionResourcesDict(TypedDict):
    host_shared_alb: NotRequired[list[GatewayConnectionAlbResourcesDict]]
