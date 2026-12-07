from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_group_provider_update import AutoScalingGroupProviderUpdate, AutoScalingGroupProviderUpdateDict
from .update_managed_instances_provider_configuration import (
    UpdateManagedInstancesProviderConfiguration,
    UpdateManagedInstancesProviderConfigurationDict,
)


class UpdateCapacityProviderRequest(SdkBaseModel):
    name: str
    """The name of the capacity provider to update."""

    cluster: Optional[str] = UNSET
    """The name of the cluster that contains the capacity provider to update. Managed instances capacity providers are
    cluster-scoped and can only be updated within their associated cluster."""

    auto_scaling_group_provider: Optional[AutoScalingGroupProviderUpdate] = Field(
        default=UNSET, alias="autoScalingGroupProvider"
    )
    managed_instances_provider: Optional[UpdateManagedInstancesProviderConfiguration] = Field(
        default=UNSET, alias="managedInstancesProvider"
    )


class UpdateCapacityProviderRequestDict(TypedDict):
    name: str
    cluster: NotRequired[str]
    auto_scaling_group_provider: NotRequired[AutoScalingGroupProviderUpdateDict]
    managed_instances_provider: NotRequired[UpdateManagedInstancesProviderConfigurationDict]
