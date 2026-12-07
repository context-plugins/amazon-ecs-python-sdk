from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcLatticeAdvancedConfiguration(SdkBaseModel):
    alternate_target_group_arn: Optional[str] = Field(default=UNSET, alias="alternateTargetGroupArn")
    """The Amazon Resource Name (ARN) of the alternate target group associated with the VPC Lattice Configuration for
    Amazon ECS blue/green deployments."""

    production_listener_rule: Optional[str] = Field(default=UNSET, alias="productionListenerRule")
    """The Amazon Resource Name (ARN) that identifies the production listener rule or listener for routing production
    traffic."""

    test_listener_rule: Optional[str] = Field(default=UNSET, alias="testListenerRule")
    """The Amazon Resource Name (ARN) that identifies the test listener rule or listener for routing test traffic."""


class VpcLatticeAdvancedConfigurationDict(TypedDict):
    alternate_target_group_arn: NotRequired[str]
    production_listener_rule: NotRequired[str]
    test_listener_rule: NotRequired[str]
