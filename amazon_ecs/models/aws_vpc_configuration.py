from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.assign_public_ip import AssignPublicIpOrStr


class AwsVpcConfiguration(SdkBaseModel):
    subnets: list[str]
    """The IDs of the subnets associated with the task or service. There's a limit of 16 subnets that can be specified.
    All specified subnets must be from the same VPC."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    """The IDs of the security groups associated with the task or service. If you don't specify a security group, the
    default security group for the VPC is used. There's a limit of 5 security groups that can be specified. All
    specified security groups must be from the same VPC."""

    assign_public_ip: Optional[AssignPublicIpOrStr] = Field(default=UNSET, alias="assignPublicIp")
    """Whether the task's elastic network interface receives a public IP address. Consider the following when you set
    this value: When you use create-service or update-service, the default is DISABLED. When the service
    deploymentController is ECS, the value must be DISABLED."""


class AwsVpcConfigurationDict(TypedDict):
    subnets: list[str]
    security_groups: NotRequired[list[str]]
    assign_public_ip: NotRequired[AssignPublicIpOrStr]
