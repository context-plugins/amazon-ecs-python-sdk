from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GatewayRouteLoadBalancerSecurityGroup(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the security group."""

    rule_arns: Optional[list[str]] = Field(default=UNSET, alias="ruleArns")
    """The Amazon Resource Names (ARNs) of the security group rules."""


class GatewayRouteLoadBalancerSecurityGroupDict(TypedDict):
    arn: NotRequired[str]
    rule_arns: NotRequired[list[str]]
