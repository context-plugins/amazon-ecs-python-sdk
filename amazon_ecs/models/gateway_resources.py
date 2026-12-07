from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_infrastructure_resources import GatewayInfrastructureResources, GatewayInfrastructureResourcesDict


class GatewayResources(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    resources: Optional[GatewayInfrastructureResources] = UNSET
    """Exactly one member is set."""


class GatewayResourcesDict(TypedDict):
    gateway_arn: NotRequired[str]
    resources: NotRequired[GatewayInfrastructureResourcesDict]
