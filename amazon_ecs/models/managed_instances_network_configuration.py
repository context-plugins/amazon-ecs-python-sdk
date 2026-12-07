from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedInstancesNetworkConfiguration(SdkBaseModel):
    subnets: Optional[list[str]] = UNSET
    """The list of subnet IDs where Amazon ECS can launch Amazon ECS Managed Instances. Instances are distributed across
    the specified subnets for high availability. All subnets must be in the same VPC."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    """The list of security group IDs to apply to Amazon ECS Managed Instances. These security groups control the
    network traffic allowed to and from the instances."""


class ManagedInstancesNetworkConfigurationDict(TypedDict):
    subnets: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
