from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElbGatewayResources(SdkBaseModel):
    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="loadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    listener_arn: Optional[str] = Field(default=UNSET, alias="listenerArn")
    """The Amazon Resource Name (ARN) of the listener on the load balancer."""

    security_group: Optional[str] = Field(default=UNSET, alias="securityGroup")
    """The ID of the security group attached to the load balancer."""

    gateway_route_arns: Optional[list[str]] = Field(default=UNSET, alias="gatewayRouteArns")
    """The Amazon Resource Names (ARNs) of the gateway routes that use this load balancer for ingress."""


class ElbGatewayResourcesDict(TypedDict):
    load_balancer_arn: NotRequired[str]
    listener_arn: NotRequired[str]
    security_group: NotRequired[str]
    gateway_route_arns: NotRequired[list[str]]
