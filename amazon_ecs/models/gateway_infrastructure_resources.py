from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elb_gateway_resources import ElbGatewayResources, ElbGatewayResourcesDict


class GatewayInfrastructureResources(SdkBaseModel):
    """Exactly one member is set."""

    host_shared_alb: Optional[list[ElbGatewayResources]] = Field(default=UNSET, alias="hostSharedAlb")
    """The Application Load Balancer resource groups for a host-based, shared ALB gateway."""


class GatewayInfrastructureResourcesDict(TypedDict):
    host_shared_alb: NotRequired[list[ElbGatewayResourcesDict]]
