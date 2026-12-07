from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_group_provider import AutoScalingGroupProvider, AutoScalingGroupProviderDict
from .enums.status_capacity_provider import StatusCapacityProviderOrStr
from .enums.type_amazon_ec2_container_service_capacity_providers_api import (
    TypeAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
)
from .enums.update_status import UpdateStatusOrStr
from .managed_instances_provider import ManagedInstancesProvider, ManagedInstancesProviderDict
from .tag_model import TagModel, TagModelDict


class CapacityProvider(SdkBaseModel):
    capacity_provider_arn: Optional[str] = Field(default=UNSET, alias="capacityProviderArn")
    """The Amazon Resource Name (ARN) that identifies the capacity provider."""

    name: Optional[str] = UNSET
    """The name of the capacity provider."""

    cluster: Optional[str] = UNSET
    """The cluster that this capacity provider is associated with. Managed instances capacity providers are
    cluster-scoped, meaning they can only be used within their associated cluster. This is required for Managed
    instances."""

    status: Optional[StatusCapacityProviderOrStr] = UNSET
    """The current status of the capacity provider. Only capacity providers in an ACTIVE state can be used in a cluster.
    When a capacity provider is successfully deleted, it has an INACTIVE status."""

    auto_scaling_group_provider: Optional[AutoScalingGroupProvider] = Field(
        default=UNSET, alias="autoScalingGroupProvider"
    )
    managed_instances_provider: Optional[ManagedInstancesProvider] = Field(
        default=UNSET, alias="managedInstancesProvider"
    )
    update_status: Optional[UpdateStatusOrStr] = Field(default=UNSET, alias="updateStatus")
    """The update status of the capacity provider. The following are the possible states that is returned.
    DELETE_IN_PROGRESS The capacity provider is in the process of being deleted. DELETE_COMPLETE The capacity provider
    was successfully deleted and has an INACTIVE status. DELETE_FAILED The capacity provider can't be deleted. The
    update status reason provides further details about why the delete failed."""

    update_status_reason: Optional[str] = Field(default=UNSET, alias="updateStatusReason")
    """The update status reason. This provides further details about the update status for the capacity provider."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the capacity provider to help you categorize and organize it. Each tag consists of
    a key and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of tags
    per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value. Maximum
    key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your tagging
    schema is used across multiple services and resources, remember that other services may have restrictions on allowed
    characters. Generall"""

    type_: Optional[TypeAmazonEc2ContainerServiceCapacityProvidersApiOrStr] = Field(default=UNSET, alias="type")
    """The type of capacity provider. For Amazon ECS Managed Instances, this value is MANAGED_INSTANCES, indicating that
    Amazon ECS manages the underlying Amazon EC2 instances on your behalf."""


class CapacityProviderDict(TypedDict):
    capacity_provider_arn: NotRequired[str]
    name: NotRequired[str]
    cluster: NotRequired[str]
    status: NotRequired[StatusCapacityProviderOrStr]
    auto_scaling_group_provider: NotRequired[AutoScalingGroupProviderDict]
    managed_instances_provider: NotRequired[ManagedInstancesProviderDict]
    update_status: NotRequired[UpdateStatusOrStr]
    update_status_reason: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    type_: NotRequired[TypeAmazonEc2ContainerServiceCapacityProvidersApiOrStr]
