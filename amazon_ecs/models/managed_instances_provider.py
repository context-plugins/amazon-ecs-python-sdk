from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_repair_configuration import AutoRepairConfiguration, AutoRepairConfigurationDict
from .enums.propagate_tags_amazon_ec2_container_service_capacity_providers_api import (
    PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
)
from .infrastructure_optimization import InfrastructureOptimization, InfrastructureOptimizationDict
from .instance_launch_template import InstanceLaunchTemplate, InstanceLaunchTemplateDict


class ManagedInstancesProvider(SdkBaseModel):
    infrastructure_role_arn: Optional[str] = Field(default=UNSET, alias="infrastructureRoleArn")
    """The Amazon Resource Name (ARN) of the infrastructure role that Amazon ECS assumes to manage instances. This role
    must include permissions for Amazon EC2 instance lifecycle management, networking, and any additional Amazon Web
    Services services required for your workloads. For more information, see Amazon ECS infrastructure IAM role in the
    Amazon ECS Developer Guide."""

    instance_launch_template: Optional[InstanceLaunchTemplate] = Field(default=UNSET, alias="instanceLaunchTemplate")
    propagate_tags: Optional[PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApiOrStr] = Field(
        default=UNSET, alias="propagateTags"
    )
    """Determines whether tags from the capacity provider are automatically applied to Amazon ECS Managed Instances.
    This helps with cost allocation and resource management by ensuring consistent tagging across your
    infrastructure."""

    infrastructure_optimization: Optional[InfrastructureOptimization] = Field(
        default=UNSET, alias="infrastructureOptimization"
    )
    auto_repair_configuration: Optional[AutoRepairConfiguration] = Field(default=UNSET, alias="autoRepairConfiguration")


class ManagedInstancesProviderDict(TypedDict):
    infrastructure_role_arn: NotRequired[str]
    instance_launch_template: NotRequired[InstanceLaunchTemplateDict]
    propagate_tags: NotRequired[PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApiOrStr]
    infrastructure_optimization: NotRequired[InfrastructureOptimizationDict]
    auto_repair_configuration: NotRequired[AutoRepairConfigurationDict]
