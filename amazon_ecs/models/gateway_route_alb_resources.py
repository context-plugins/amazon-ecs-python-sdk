from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_route_load_balancer_security_group import (
    GatewayRouteLoadBalancerSecurityGroup,
    GatewayRouteLoadBalancerSecurityGroupDict,
)


class GatewayRouteAlbResources(SdkBaseModel):
    acm_certificate_arn: Optional[str] = Field(default=UNSET, alias="acmCertificateArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Certificate Manager certificate."""

    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="loadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    listener_arn: Optional[str] = Field(default=UNSET, alias="listenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    listener_rule_arn: Optional[str] = Field(default=UNSET, alias="listenerRuleArn")
    """The Amazon Resource Name (ARN) of the listener rule for production traffic."""

    test_listener_rule_arns: Optional[list[str]] = Field(default=UNSET, alias="testListenerRuleArns")
    """The Amazon Resource Names (ARNs) of the listener rules for test traffic. There is one rule except when a test
    header configuration is being changed to another."""

    load_balancer_security_groups: Optional[list[GatewayRouteLoadBalancerSecurityGroup]] = Field(
        default=UNSET, alias="loadBalancerSecurityGroups"
    )
    """The security groups attached to the load balancer."""

    service_security_group_arn: Optional[str] = Field(default=UNSET, alias="serviceSecurityGroupArn")
    """The Amazon Resource Name (ARN) of the service security group in which the gateway manages the ingress rule for
    this route."""


class GatewayRouteAlbResourcesDict(TypedDict):
    acm_certificate_arn: NotRequired[str]
    load_balancer_arn: NotRequired[str]
    listener_arn: NotRequired[str]
    listener_rule_arn: NotRequired[str]
    test_listener_rule_arns: NotRequired[list[str]]
    load_balancer_security_groups: NotRequired[list[GatewayRouteLoadBalancerSecurityGroupDict]]
    service_security_group_arn: NotRequired[str]
