from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .container_image import ContainerImage, ContainerImageDict
from .deployment_ephemeral_storage import DeploymentEphemeralStorage, DeploymentEphemeralStorageDict
from .ecs_managed_resources import EcsManagedResources, EcsManagedResourcesDict
from .enums.launch_type_amazon_ec2_container_service_operations_api import (
    LaunchTypeAmazonEc2ContainerServiceOperationsApiOrStr,
)
from .gateway_connector import GatewayConnector, GatewayConnectorDict
from .load_balancer import LoadBalancer, LoadBalancerDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .resolved_configuration import ResolvedConfiguration, ResolvedConfigurationDict
from .service_connect_configuration import ServiceConnectConfiguration, ServiceConnectConfigurationDict
from .service_registry import ServiceRegistry, ServiceRegistryDict
from .service_revision_overrides import ServiceRevisionOverrides, ServiceRevisionOverridesDict
from .service_volume_configuration import ServiceVolumeConfiguration, ServiceVolumeConfigurationDict
from .vpc_lattice_configuration import VpcLatticeConfiguration, VpcLatticeConfigurationDict


class ServiceRevision(SdkBaseModel):
    service_revision_arn: Optional[str] = Field(default=UNSET, alias="serviceRevisionArn")
    """The ARN of the service revision."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The ARN of the service for the service revision."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The ARN of the cluster that hosts the service."""

    task_definition: Optional[str] = Field(default=UNSET, alias="taskDefinition")
    """The task definition the service revision uses."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The capacity provider strategy the service revision uses."""

    launch_type: Optional[LaunchTypeAmazonEc2ContainerServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="launchType"
    )
    """The launch type the service revision uses."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """For the Fargate launch type, the platform version the service revision uses."""

    platform_family: Optional[str] = Field(default=UNSET, alias="platformFamily")
    """The platform family the service revision uses."""

    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """The load balancers the service revision uses."""

    service_registries: Optional[list[ServiceRegistry]] = Field(default=UNSET, alias="serviceRegistries")
    """The service registries (for Service Discovery) the service revision uses."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    container_images: Optional[list[ContainerImage]] = Field(default=UNSET, alias="containerImages")
    """The container images the service revision uses."""

    guard_duty_enabled: Optional[bool] = Field(default=UNSET, alias="guardDutyEnabled")
    """Indicates whether Runtime Monitoring is turned on."""

    service_connect_configuration: Optional[ServiceConnectConfiguration] = Field(
        default=UNSET, alias="serviceConnectConfiguration"
    )
    volume_configurations: Optional[list[ServiceVolumeConfiguration]] = Field(
        default=UNSET, alias="volumeConfigurations"
    )
    """The volumes that are configured at deployment that the service revision uses."""

    fargate_ephemeral_storage: Optional[DeploymentEphemeralStorage] = Field(
        default=UNSET, alias="fargateEphemeralStorage"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time that the service revision was created. The format is yyyy-mm-dd HH:mm:ss.SSSSS."""

    vpc_lattice_configurations: Optional[list[VpcLatticeConfiguration]] = Field(
        default=UNSET, alias="vpcLatticeConfigurations"
    )
    """The VPC Lattice configuration for the service revision."""

    resolved_configuration: Optional[ResolvedConfiguration] = Field(default=UNSET, alias="resolvedConfiguration")
    ecs_managed_resources: Optional[EcsManagedResources] = Field(default=UNSET, alias="ecsManagedResources")
    overrides: Optional[ServiceRevisionOverrides] = UNSET
    gateway_connectors: Optional[list[GatewayConnector]] = Field(default=UNSET, alias="gatewayConnectors")
    """The gateway connectors that are associated with the service revision."""

    monitoring: Optional[MonitoringConfiguration] = UNSET


class ServiceRevisionDict(TypedDict):
    service_revision_arn: NotRequired[str]
    service_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    task_definition: NotRequired[str]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    launch_type: NotRequired[LaunchTypeAmazonEc2ContainerServiceOperationsApiOrStr]
    platform_version: NotRequired[str]
    platform_family: NotRequired[str]
    load_balancers: NotRequired[list[LoadBalancerDict]]
    service_registries: NotRequired[list[ServiceRegistryDict]]
    network_configuration: NotRequired[NetworkConfigurationDict]
    container_images: NotRequired[list[ContainerImageDict]]
    guard_duty_enabled: NotRequired[bool]
    service_connect_configuration: NotRequired[ServiceConnectConfigurationDict]
    volume_configurations: NotRequired[list[ServiceVolumeConfigurationDict]]
    fargate_ephemeral_storage: NotRequired[DeploymentEphemeralStorageDict]
    created_at: NotRequired[RFC3339DateTime]
    vpc_lattice_configurations: NotRequired[list[VpcLatticeConfigurationDict]]
    resolved_configuration: NotRequired[ResolvedConfigurationDict]
    ecs_managed_resources: NotRequired[EcsManagedResourcesDict]
    overrides: NotRequired[ServiceRevisionOverridesDict]
    gateway_connectors: NotRequired[list[GatewayConnectorDict]]
    monitoring: NotRequired[MonitoringConfigurationDict]
