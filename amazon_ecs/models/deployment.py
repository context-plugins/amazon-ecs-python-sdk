from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .deployment_ephemeral_storage import DeploymentEphemeralStorage, DeploymentEphemeralStorageDict
from .enums.launch_type_deployment import LaunchTypeDeploymentOrStr
from .enums.rollout_state import RolloutStateOrStr
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .service_connect_configuration import ServiceConnectConfiguration, ServiceConnectConfigurationDict
from .service_connect_service_resource import ServiceConnectServiceResource, ServiceConnectServiceResourceDict
from .service_volume_configuration import ServiceVolumeConfiguration, ServiceVolumeConfigurationDict
from .vpc_lattice_configuration import VpcLatticeConfiguration, VpcLatticeConfigurationDict


class Deployment(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the deployment."""

    status: Optional[str] = UNSET
    """The status of the deployment. The following describes each state. PRIMARY The most recent deployment of a
    service. ACTIVE A service deployment that still has running tasks, but are in the process of being replaced with a
    new PRIMARY deployment. INACTIVE A deployment that has been completely replaced."""

    task_definition: Optional[str] = Field(default=UNSET, alias="taskDefinition")
    """The most recent task definition that was specified for the tasks in the service to use."""

    desired_count: Optional[int] = Field(default=UNSET, alias="desiredCount")
    """The most recent desired count of tasks that was specified for the service to deploy or maintain."""

    pending_count: Optional[int] = Field(default=UNSET, alias="pendingCount")
    """The number of tasks in the deployment that are in the PENDING status."""

    running_count: Optional[int] = Field(default=UNSET, alias="runningCount")
    """The number of tasks in the deployment that are in the RUNNING status."""

    failed_tasks: Optional[int] = Field(default=UNSET, alias="failedTasks")
    """The number of consecutively failed tasks in the deployment. A task is considered a failure if the service
    scheduler can't launch the task, the task doesn't transition to a RUNNING state, or if it fails any of its defined
    health checks and is stopped. Once a service deployment has one or more successfully running tasks, the failed task
    count resets to zero and stops being evaluated."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the service deployment was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for the time when the service deployment was last updated."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The capacity provider strategy that the deployment is using."""

    launch_type: Optional[LaunchTypeDeploymentOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type the tasks in the service are using. For more information, see Amazon ECS Launch Types in the
    Amazon Elastic Container Service Developer Guide."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The platform version that your tasks in the service run on. A platform version is only specified for tasks using
    the Fargate launch type. If one isn't specified, the LATEST platform version is used. For more information, see
    Fargate Platform Versions in the Amazon Elastic Container Service Developer Guide."""

    platform_family: Optional[str] = Field(default=UNSET, alias="platformFamily")
    """The operating system that your tasks in the service, or tasks are running on. A platform family is specified only
    for tasks using the Fargate launch type. All tasks that run as part of this service must use the same platformFamily
    value as the service, for example, LINUX.."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    rollout_state: Optional[RolloutStateOrStr] = Field(default=UNSET, alias="rolloutState")
    """The rolloutState of a service is only returned for services that use the rolling update (ECS) deployment type
    that aren't behind a Classic Load Balancer. The rollout state of the deployment. When a service deployment is
    started, it begins in an IN_PROGRESS state. When the service reaches a steady state, the deployment transitions to a
    COMPLETED state. If the service fails to reach a steady state and circuit breaker is turned on, the deployment
    transitions to a FAILED state. A deployment in FAILED state doesn't launch any new tasks. For more information, see
    DeploymentCircuitBreaker."""

    rollout_state_reason: Optional[str] = Field(default=UNSET, alias="rolloutStateReason")
    """A description of the rollout state of a deployment."""

    service_connect_configuration: Optional[ServiceConnectConfiguration] = Field(
        default=UNSET, alias="serviceConnectConfiguration"
    )
    service_connect_resources: Optional[list[ServiceConnectServiceResource]] = Field(
        default=UNSET, alias="serviceConnectResources"
    )
    """The list of Service Connect resources that are associated with this deployment. Each list entry maps a discovery
    name to a Cloud Map service name."""

    volume_configurations: Optional[list[ServiceVolumeConfiguration]] = Field(
        default=UNSET, alias="volumeConfigurations"
    )
    """The details of the volume that was configuredAtLaunch. You can configure different settings like the size,
    throughput, volumeType, and ecryption in ServiceManagedEBSVolumeConfiguration. The name of the volume must match the
    name from the task definition."""

    fargate_ephemeral_storage: Optional[DeploymentEphemeralStorage] = Field(
        default=UNSET, alias="fargateEphemeralStorage"
    )
    vpc_lattice_configurations: Optional[list[VpcLatticeConfiguration]] = Field(
        default=UNSET, alias="vpcLatticeConfigurations"
    )
    """The VPC Lattice configuration for the service deployment."""


class DeploymentDict(TypedDict):
    id: NotRequired[str]
    status: NotRequired[str]
    task_definition: NotRequired[str]
    desired_count: NotRequired[int]
    pending_count: NotRequired[int]
    running_count: NotRequired[int]
    failed_tasks: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    launch_type: NotRequired[LaunchTypeDeploymentOrStr]
    platform_version: NotRequired[str]
    platform_family: NotRequired[str]
    network_configuration: NotRequired[NetworkConfigurationDict]
    rollout_state: NotRequired[RolloutStateOrStr]
    rollout_state_reason: NotRequired[str]
    service_connect_configuration: NotRequired[ServiceConnectConfigurationDict]
    service_connect_resources: NotRequired[list[ServiceConnectServiceResourceDict]]
    volume_configurations: NotRequired[list[ServiceVolumeConfigurationDict]]
    fargate_ephemeral_storage: NotRequired[DeploymentEphemeralStorageDict]
    vpc_lattice_configurations: NotRequired[list[VpcLatticeConfigurationDict]]
