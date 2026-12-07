from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_active import StatusActiveOrStr


class GatewayRouteSummary(SdkBaseModel):
    gateway_route_arn: Optional[str] = Field(default=UNSET, alias="gatewayRouteArn")
    """The Amazon Resource Name (ARN) of the gateway route."""

    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The Amazon Resource Name (ARN) of the service."""

    service_container_port_name: Optional[str] = Field(default=UNSET, alias="serviceContainerPortName")
    """The task definition container port name that the route targets on the service."""

    status: Optional[StatusActiveOrStr] = UNSET
    """The status of the gateway route."""


class GatewayRouteSummaryDict(TypedDict):
    gateway_route_arn: NotRequired[str]
    gateway_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    service_arn: NotRequired[str]
    service_container_port_name: NotRequired[str]
    status: NotRequired[StatusActiveOrStr]
