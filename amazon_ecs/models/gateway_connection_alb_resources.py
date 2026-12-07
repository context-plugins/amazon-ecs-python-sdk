from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GatewayConnectionAlbResources(SdkBaseModel):
    acm_certificate_arn: Optional[str] = Field(default=UNSET, alias="acmCertificateArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Certificate Manager certificate that is attached to the
    load balancer listener."""

    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="loadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    load_balancer_security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="loadBalancerSecurityGroupArns")
    """The Amazon Resource Names (ARNs) of the security groups that the gateway attaches to the load balancer."""

    listener_arn: Optional[str] = Field(default=UNSET, alias="listenerArn")
    """The Amazon Resource Name (ARN) of the listener on the load balancer."""

    listener_rule_arn: Optional[str] = Field(default=UNSET, alias="listenerRuleArn")
    """The Amazon Resource Name (ARN) of the listener rule that routes production traffic to the service."""

    test_listener_rule_arn: Optional[str] = Field(default=UNSET, alias="testListenerRuleArn")
    """The Amazon Resource Name (ARN) of the listener rule that routes test traffic to the service during progressive
    deployments."""

    target_group_arn: Optional[str] = Field(default=UNSET, alias="targetGroupArn")
    """The Amazon Resource Name (ARN) of the target group that receives production traffic."""

    alternate_target_group_arn: Optional[str] = Field(default=UNSET, alias="alternateTargetGroupArn")
    """The Amazon Resource Name (ARN) of the alternate target group that the gateway uses during progressive
    deployments."""


class GatewayConnectionAlbResourcesDict(TypedDict):
    acm_certificate_arn: NotRequired[str]
    load_balancer_arn: NotRequired[str]
    load_balancer_security_group_arns: NotRequired[list[str]]
    listener_arn: NotRequired[str]
    listener_rule_arn: NotRequired[str]
    test_listener_rule_arn: NotRequired[str]
    target_group_arn: NotRequired[str]
    alternate_target_group_arn: NotRequired[str]
