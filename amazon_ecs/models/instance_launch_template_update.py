from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_request import CapacityReservationRequest, CapacityReservationRequestDict
from .enums.monitoring import MonitoringOrStr
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict
from .managed_instances_local_storage_configuration import (
    ManagedInstancesLocalStorageConfiguration,
    ManagedInstancesLocalStorageConfigurationDict,
)
from .managed_instances_network_configuration import (
    ManagedInstancesNetworkConfiguration,
    ManagedInstancesNetworkConfigurationDict,
)
from .managed_instances_storage_configuration import (
    ManagedInstancesStorageConfiguration,
    ManagedInstancesStorageConfigurationDict,
)


class InstanceLaunchTemplateUpdate(SdkBaseModel):
    ec2_instance_profile_arn: Optional[str] = Field(default=UNSET, alias="ec2InstanceProfileArn")
    """The updated Amazon Resource Name (ARN) of the instance profile. The new instance profile must have the necessary
    permissions for your tasks. For more information, see Amazon ECS instance profile for Managed Instances in the
    Amazon ECS Developer Guide."""

    network_configuration: Optional[ManagedInstancesNetworkConfiguration] = Field(
        default=UNSET, alias="networkConfiguration"
    )
    storage_configuration: Optional[ManagedInstancesStorageConfiguration] = Field(
        default=UNSET, alias="storageConfiguration"
    )
    instance_metadata_tags_propagation: Optional[bool] = Field(default=UNSET, alias="instanceMetadataTagsPropagation")
    r"""Determines whether tags are propagated to the instance metadata service (IMDS) for Amazon EC2 instances launched
    by the Managed Instances capacity provider. When enabled, all tags associated with the instance are available
    through the instance metadata service. When disabled, tags are not propagated to IMDS. Disable this setting if your
    tags contain characters that are not compatible with IMDS, such as /. IMDS requires tag keys to match the pattern
    [0-9a-zA-Z\-_+=,.@:]{1,255}. The default value is true. For more information, see Work with instance tags in
    instance metadata in the Amazon EC2 Us"""

    local_storage_configuration: Optional[ManagedInstancesLocalStorageConfiguration] = Field(
        default=UNSET, alias="localStorageConfiguration"
    )
    monitoring: Optional[MonitoringOrStr] = UNSET
    """CloudWatch provides two categories of monitoring: basic monitoring and detailed monitoring. By default, your
    managed instance is configured for basic monitoring. You can optionally enable detailed monitoring to help you more
    quickly identify and act on operational issues. You can enable or turn off detailed monitoring at launch or when the
    managed instance is running or stopped. For more information, see Detailed monitoring for Amazon ECS Managed
    Instances in the Amazon ECS Developer Guide."""

    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="instanceRequirements")
    capacity_reservations: Optional[CapacityReservationRequest] = Field(default=UNSET, alias="capacityReservations")


class InstanceLaunchTemplateUpdateDict(TypedDict):
    ec2_instance_profile_arn: NotRequired[str]
    network_configuration: NotRequired[ManagedInstancesNetworkConfigurationDict]
    storage_configuration: NotRequired[ManagedInstancesStorageConfigurationDict]
    instance_metadata_tags_propagation: NotRequired[bool]
    local_storage_configuration: NotRequired[ManagedInstancesLocalStorageConfigurationDict]
    monitoring: NotRequired[MonitoringOrStr]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
    capacity_reservations: NotRequired[CapacityReservationRequestDict]
