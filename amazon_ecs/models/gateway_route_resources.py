from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_route_alb_resources import GatewayRouteAlbResources, GatewayRouteAlbResourcesDict


class GatewayRouteResources(SdkBaseModel):
    """Exactly one member is set."""

    host_shared_alb: Optional[list[GatewayRouteAlbResources]] = Field(default=UNSET, alias="hostSharedAlb")
    """The Application Load Balancer resources for a host-based, shared ALB gateway."""


class GatewayRouteResourcesDict(TypedDict):
    host_shared_alb: NotRequired[list[GatewayRouteAlbResourcesDict]]
