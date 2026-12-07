from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_request import CapacityReservationRequest, CapacityReservationRequestDict
from .enums.capacity_option_type import CapacityOptionTypeOrStr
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


class InstanceLaunchTemplate(SdkBaseModel):
    ec2_instance_profile_arn: str = Field(alias="ec2InstanceProfileArn")
    """The Amazon Resource Name (ARN) of the instance profile that Amazon ECS applies to Amazon ECS Managed Instances.
    This instance profile must include the necessary permissions for your tasks to access Amazon Web Services services
    and resources. For more information, see Amazon ECS instance profile for Managed Instances in the Amazon ECS
    Developer Guide."""

    network_configuration: ManagedInstancesNetworkConfiguration = Field(alias="networkConfiguration")
    storage_configuration: Optional[ManagedInstancesStorageConfiguration] = Field(
        default=UNSET, alias="storageConfiguration"
    )
    local_storage_configuration: Optional[ManagedInstancesLocalStorageConfiguration] = Field(
        default=UNSET, alias="localStorageConfiguration"
    )
    monitoring: Optional[MonitoringOrStr] = UNSET
    """CloudWatch provides two categories of monitoring: basic monitoring and detailed monitoring. By default, your
    managed instance is configured for basic monitoring. You can optionally enable detailed monitoring to help you more
    quickly identify and act on operational issues. You can enable or turn off detailed monitoring at launch or when the
    managed instance is running or stopped. For more information, see Detailed monitoring for Amazon ECS Managed
    Instances in the Amazon ECS Developer Guide."""

    capacity_option_type: Optional[CapacityOptionTypeOrStr] = Field(default=UNSET, alias="capacityOptionType")
    """The capacity option type. This determines whether Amazon ECS launches On-Demand, Spot or Capacity Reservation
    Instances for your managed instance capacity provider. Valid values are: ON_DEMAND - Launches standard On-Demand
    Instances. On-Demand Instances provide predictable pricing and availability. SPOT - Launches Spot Instances that use
    spare Amazon EC2 capacity at reduced cost. Spot Instances can be interrupted by Amazon EC2 with a two-minute
    notification when the capacity is needed back. RESERVED - Launches Instances using Amazon EC2 Capacity Reservations.
    Capacity Reservations allow you to"""

    instance_metadata_tags_propagation: Optional[bool] = Field(default=UNSET, alias="instanceMetadataTagsPropagation")
    r"""Determines whether tags are propagated to the instance metadata service (IMDS) for Amazon EC2 instances launched
    by the Managed Instances capacity provider. When enabled, all tags associated with the instance are available
    through the instance metadata service. When disabled, tags are not propagated to IMDS. Disable this setting if your
    tags contain characters that are not compatible with IMDS, such as /. IMDS requires tag keys to match the pattern
    [0-9a-zA-Z\-_+=,.@:]{1,255}. The default value is true. For more information, see Work with instance tags in
    instance metadata in the Amazon EC2 Us"""

    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="instanceRequirements")
    fips_enabled: Optional[bool] = Field(default=UNSET, alias="fipsEnabled")
    """Determines whether to enable FIPS 140-2 validated cryptographic modules on EC2 instances launched by the capacity
    provider. If true, instances use FIPS-compliant cryptographic algorithms and modules for enhanced security
    compliance. If false, instances use standard cryptographic implementations. If not specified, instances are launched
    with FIPS enabled in Amazon Web Services GovCloud (US) regions and FIPS disabled in other regions."""

    capacity_reservations: Optional[CapacityReservationRequest] = Field(default=UNSET, alias="capacityReservations")
    nitro_enclaves_enabled: Optional[bool] = Field(default=UNSET, alias="nitroEnclavesEnabled")
    """Specifies whether instances that this capacity provider launches have Nitro Sandbox enabled. Enable this setting
    to run tasks that use the ISOLATED_SANDBOX or CONFIDENTIAL_SANDBOX isolation mode. When you enable this setting, the
    capacity provider must include at least one instance type that supports Nitro Sandbox. You can't enable this setting
    together with local storage (the useLocalStorage setting in localStorageConfiguration). The default value is false.
    For more information, see Isolated and confidential tasks in Amazon Elastic Container Service Developer Guide."""


class InstanceLaunchTemplateDict(TypedDict):
    ec2_instance_profile_arn: str
    network_configuration: ManagedInstancesNetworkConfigurationDict
    storage_configuration: NotRequired[ManagedInstancesStorageConfigurationDict]
    local_storage_configuration: NotRequired[ManagedInstancesLocalStorageConfigurationDict]
    monitoring: NotRequired[MonitoringOrStr]
    capacity_option_type: NotRequired[CapacityOptionTypeOrStr]
    instance_metadata_tags_propagation: NotRequired[bool]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
    fips_enabled: NotRequired[bool]
    capacity_reservations: NotRequired[CapacityReservationRequestDict]
    nitro_enclaves_enabled: NotRequired[bool]
