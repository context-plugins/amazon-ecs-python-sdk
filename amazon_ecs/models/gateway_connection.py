from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_type_gateway_connection import AccessTypeGatewayConnectionOrStr
from .enums.status_gateway_connection import StatusGatewayConnectionOrStr
from .gateway_connection_resources import GatewayConnectionResources, GatewayConnectionResourcesDict


class GatewayConnection(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    gateway_route_arn: Optional[str] = Field(default=UNSET, alias="gatewayRouteArn")
    """The Amazon Resource Name (ARN) of the gateway route for the connection."""

    port_name: Optional[str] = Field(default=UNSET, alias="portName")
    """The name of the service port that receives gateway-managed ingress traffic."""

    service_url: Optional[str] = Field(default=UNSET, alias="serviceUrl")
    """The URL that the gateway uses to route ingress traffic to the service."""

    access_type: Optional[AccessTypeGatewayConnectionOrStr] = Field(default=UNSET, alias="accessType")
    """The access type of the gateway ingress path. Valid values: PUBLIC - The ingress path is publicly accessible.
    PRIVATE - The ingress path is only accessible privately."""

    status: Optional[StatusGatewayConnectionOrStr] = UNSET
    """The status of the gateway route for the connection."""

    resources: Optional[GatewayConnectionResources] = UNSET
    """Exactly one member is set."""


class GatewayConnectionDict(TypedDict):
    gateway_arn: NotRequired[str]
    gateway_route_arn: NotRequired[str]
    port_name: NotRequired[str]
    service_url: NotRequired[str]
    access_type: NotRequired[AccessTypeGatewayConnectionOrStr]
    status: NotRequired[StatusGatewayConnectionOrStr]
    resources: NotRequired[GatewayConnectionResourcesDict]
