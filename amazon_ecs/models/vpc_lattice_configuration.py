from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_lattice_advanced_configuration import VpcLatticeAdvancedConfiguration, VpcLatticeAdvancedConfigurationDict


class VpcLatticeConfiguration(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role to associate with this VPC Lattice configuration. This is the Amazon ECS infrastructure
    IAM role that is used to manage your VPC Lattice infrastructure."""

    target_group_arn: str = Field(alias="targetGroupArn")
    """The full Amazon Resource Name (ARN) of the target group or groups associated with the VPC Lattice configuration
    that the Amazon ECS tasks will be registered to."""

    port_name: str = Field(alias="portName")
    """The name of the port mapping to register in the VPC Lattice target group. This is the name of the portMapping you
    defined in your task definition."""

    advanced_configuration: Optional[VpcLatticeAdvancedConfiguration] = Field(
        default=UNSET, alias="advancedConfiguration"
    )


class VpcLatticeConfigurationDict(TypedDict):
    role_arn: str
    target_group_arn: str
    port_name: str
    advanced_configuration: NotRequired[VpcLatticeAdvancedConfigurationDict]
