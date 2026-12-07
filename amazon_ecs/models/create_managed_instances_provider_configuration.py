from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_repair_configuration import AutoRepairConfiguration, AutoRepairConfigurationDict
from .enums.propagate_tags_create_managed_instances_provider_configuration import (
    PropagateTagsCreateManagedInstancesProviderConfigurationOrStr,
)
from .infrastructure_optimization import InfrastructureOptimization, InfrastructureOptimizationDict
from .instance_launch_template import InstanceLaunchTemplate, InstanceLaunchTemplateDict


class CreateManagedInstancesProviderConfiguration(SdkBaseModel):
    infrastructure_role_arn: str = Field(alias="infrastructureRoleArn")
    """The Amazon Resource Name (ARN) of the infrastructure role that Amazon ECS uses to manage instances on your
    behalf. This role must have permissions to launch, terminate, and manage Amazon EC2 instances, as well as access to
    other Amazon Web Services services required for Amazon ECS Managed Instances functionality. For more information,
    see Amazon ECS infrastructure IAM role in the Amazon ECS Developer Guide."""

    instance_launch_template: InstanceLaunchTemplate = Field(alias="instanceLaunchTemplate")
    propagate_tags: Optional[PropagateTagsCreateManagedInstancesProviderConfigurationOrStr] = Field(
        default=UNSET, alias="propagateTags"
    )
    """Specifies whether to propagate tags from the capacity provider to the Amazon ECS Managed Instances. When enabled,
    tags applied to the capacity provider are automatically applied to all instances launched by this provider."""

    infrastructure_optimization: Optional[InfrastructureOptimization] = Field(
        default=UNSET, alias="infrastructureOptimization"
    )
    auto_repair_configuration: Optional[AutoRepairConfiguration] = Field(default=UNSET, alias="autoRepairConfiguration")


class CreateManagedInstancesProviderConfigurationDict(TypedDict):
    infrastructure_role_arn: str
    instance_launch_template: InstanceLaunchTemplateDict
    propagate_tags: NotRequired[PropagateTagsCreateManagedInstancesProviderConfigurationOrStr]
    infrastructure_optimization: NotRequired[InfrastructureOptimizationDict]
    auto_repair_configuration: NotRequired[AutoRepairConfigurationDict]
