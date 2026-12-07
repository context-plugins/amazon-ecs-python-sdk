from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdvancedConfiguration(SdkBaseModel):
    alternate_target_group_arn: Optional[str] = Field(default=UNSET, alias="alternateTargetGroupArn")
    """The Amazon Resource Name (ARN) of the alternate target group for Amazon ECS blue/green deployments."""

    production_listener_rule: Optional[str] = Field(default=UNSET, alias="productionListenerRule")
    """The Amazon Resource Name (ARN) that that identifies the production listener rule (in the case of an Application
    Load Balancer) or listener (in the case for an Network Load Balancer) for routing production traffic."""

    test_listener_rule: Optional[str] = Field(default=UNSET, alias="testListenerRule")
    """The Amazon Resource Name (ARN) that identifies ) that identifies the test listener rule (in the case of an
    Application Load Balancer) or listener (in the case for an Network Load Balancer) for routing test traffic."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that grants Amazon ECS permission to call the Elastic Load
    Balancing APIs for you."""


class AdvancedConfigurationDict(TypedDict):
    alternate_target_group_arn: NotRequired[str]
    production_listener_rule: NotRequired[str]
    test_listener_rule: NotRequired[str]
    role_arn: NotRequired[str]
