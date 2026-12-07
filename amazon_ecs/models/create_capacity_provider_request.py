from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_group_provider import AutoScalingGroupProvider, AutoScalingGroupProviderDict
from .create_managed_instances_provider_configuration import (
    CreateManagedInstancesProviderConfiguration,
    CreateManagedInstancesProviderConfigurationDict,
)
from .tag_model import TagModel, TagModelDict


class CreateCapacityProviderRequest(SdkBaseModel):
    name: str
    """The name of the capacity provider. Up to 255 characters are allowed. They include letters (both upper and
    lowercase letters), numbers, underscores (_), and hyphens (-). The name can't be prefixed with "aws", "ecs", or
    "fargate"."""

    cluster: Optional[str] = UNSET
    """The name of the cluster to associate with the capacity provider. When you create a capacity provider with Amazon
    ECS Managed Instances, it becomes available only within the specified cluster."""

    auto_scaling_group_provider: Optional[AutoScalingGroupProvider] = Field(
        default=UNSET, alias="autoScalingGroupProvider"
    )
    managed_instances_provider: Optional[CreateManagedInstancesProviderConfiguration] = Field(
        default=UNSET, alias="managedInstancesProvider"
    )
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the capacity provider to categorize and organize them more conveniently. Each tag
    consists of a key and an optional value. You define both of them. The following basic restrictions apply to tags:
    Maximum number of tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have
    only one value. Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters
    in UTF-8 If your tagging schema is used across multiple services and resources, remember that other services may
    have restrictions on allowed c"""


class CreateCapacityProviderRequestDict(TypedDict):
    name: str
    cluster: NotRequired[str]
    auto_scaling_group_provider: NotRequired[AutoScalingGroupProviderDict]
    managed_instances_provider: NotRequired[CreateManagedInstancesProviderConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
