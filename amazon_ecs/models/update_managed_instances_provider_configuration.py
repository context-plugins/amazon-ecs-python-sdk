from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_repair_configuration import AutoRepairConfiguration, AutoRepairConfigurationDict
from .enums.propagate_tags_update_managed_instances_provider_configuration import (
    PropagateTagsUpdateManagedInstancesProviderConfigurationOrStr,
)
from .infrastructure_optimization import InfrastructureOptimization, InfrastructureOptimizationDict
from .instance_launch_template_update import InstanceLaunchTemplateUpdate, InstanceLaunchTemplateUpdateDict


class UpdateManagedInstancesProviderConfiguration(SdkBaseModel):
    infrastructure_role_arn: str = Field(alias="infrastructureRoleArn")
    """The updated Amazon Resource Name (ARN) of the infrastructure role. The new role must have the necessary
    permissions to manage instances and access required Amazon Web Services services. For more information, see Amazon
    ECS infrastructure IAM role in the Amazon ECS Developer Guide."""

    instance_launch_template: InstanceLaunchTemplateUpdate = Field(alias="instanceLaunchTemplate")
    propagate_tags: Optional[PropagateTagsUpdateManagedInstancesProviderConfigurationOrStr] = Field(
        default=UNSET, alias="propagateTags"
    )
    """The updated tag propagation setting. When changed, this affects only new instances launched after the update."""

    infrastructure_optimization: Optional[InfrastructureOptimization] = Field(
        default=UNSET, alias="infrastructureOptimization"
    )
    auto_repair_configuration: Optional[AutoRepairConfiguration] = Field(default=UNSET, alias="autoRepairConfiguration")


class UpdateManagedInstancesProviderConfigurationDict(TypedDict):
    infrastructure_role_arn: str
    instance_launch_template: InstanceLaunchTemplateUpdateDict
    propagate_tags: NotRequired[PropagateTagsUpdateManagedInstancesProviderConfigurationOrStr]
    infrastructure_optimization: NotRequired[InfrastructureOptimizationDict]
    auto_repair_configuration: NotRequired[AutoRepairConfigurationDict]
