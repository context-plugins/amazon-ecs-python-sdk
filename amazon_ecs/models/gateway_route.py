from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_active import StatusActiveOrStr
from .gateway_route_resources import GatewayRouteResources, GatewayRouteResourcesDict


class GatewayRoute(SdkBaseModel):
    gateway_route_arn: Optional[str] = Field(default=UNSET, alias="gatewayRouteArn")
    """The Amazon Resource Name (ARN) of the gateway route."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The Amazon Resource Name (ARN) of the service associated with the route."""

    service_container_port_name: Optional[str] = Field(default=UNSET, alias="serviceContainerPortName")
    """The task definition container port name that the route targets on the service."""

    status: Optional[StatusActiveOrStr] = UNSET
    """The status of the gateway route."""

    service_url: Optional[str] = Field(default=UNSET, alias="serviceUrl")
    """The URL for accessing the service, including the https:// scheme."""

    resources: Optional[GatewayRouteResources] = UNSET
    """Exactly one member is set."""


class GatewayRouteDict(TypedDict):
    gateway_route_arn: NotRequired[str]
    service_arn: NotRequired[str]
    service_container_port_name: NotRequired[str]
    status: NotRequired[StatusActiveOrStr]
    service_url: NotRequired[str]
    resources: NotRequired[GatewayRouteResourcesDict]
