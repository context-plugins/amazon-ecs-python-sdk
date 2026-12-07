from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .deployment_ephemeral_storage import DeploymentEphemeralStorage, DeploymentEphemeralStorageDict
from .enums.launch_type_task_set import LaunchTypeTaskSetOrStr
from .enums.stability_status import StabilityStatusOrStr
from .load_balancer import LoadBalancer, LoadBalancerDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .scale import Scale, ScaleDict
from .service_registry import ServiceRegistry, ServiceRegistryDict
from .tag_model import TagModel, TagModelDict


class TaskSet(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the task set."""

    task_set_arn: Optional[str] = Field(default=UNSET, alias="taskSetArn")
    """The Amazon Resource Name (ARN) of the task set."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The Amazon Resource Name (ARN) of the service the task set exists in."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster that the service that hosts the task set exists in."""

    started_by: Optional[str] = Field(default=UNSET, alias="startedBy")
    """The tag specified when a task set is started. If an CodeDeploy deployment created the task set, the startedBy
    parameter is CODE_DEPLOY. If an external deployment created the task set, the startedBy field isn't used."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The external ID associated with the task set. If an CodeDeploy deployment created a task set, the externalId
    parameter contains the CodeDeploy deployment ID. If a task set is created for an external deployment and is
    associated with a service discovery registry, the externalId parameter contains the ECS_TASK_SET_EXTERNAL_ID Cloud
    Map attribute."""

    status: Optional[str] = UNSET
    """The status of the task set. The following describes each state. PRIMARY The task set is serving production
    traffic. ACTIVE The task set isn't serving production traffic. DRAINING The tasks in the task set are being stopped,
    and their corresponding targets are being deregistered from their target group."""

    task_definition: Optional[str] = Field(default=UNSET, alias="taskDefinition")
    """The task definition that the task set is using."""

    computed_desired_count: Optional[int] = Field(default=UNSET, alias="computedDesiredCount")
    """The computed desired count for the task set. This is calculated by multiplying the service's desiredCount by the
    task set's scale percentage. The result is always rounded up. For example, if the computed desired count is 1.2, it
    rounds up to 2 tasks."""

    pending_count: Optional[int] = Field(default=UNSET, alias="pendingCount")
    """The number of tasks in the task set that are in the PENDING status during a deployment. A task in the PENDING
    state is preparing to enter the RUNNING state. A task set enters the PENDING status when it launches for the first
    time or when it's restarted after being in the STOPPED state."""

    running_count: Optional[int] = Field(default=UNSET, alias="runningCount")
    """The number of tasks in the task set that are in the RUNNING status during a deployment. A task in the RUNNING
    state is running and ready for use."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the task set was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for the time when the task set was last updated."""

    launch_type: Optional[LaunchTypeTaskSetOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type the tasks in the task set are using. For more information, see Amazon ECS launch types in the
    Amazon Elastic Container Service Developer Guide."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The capacity provider strategy that are associated with the task set."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The Fargate platform version where the tasks in the task set are running. A platform version is only specified
    for tasks run on Fargate. For more information, see Fargate platform versions in the Amazon Elastic Container
    Service Developer Guide."""

    platform_family: Optional[str] = Field(default=UNSET, alias="platformFamily")
    """The operating system that your tasks in the set are running on. A platform family is specified only for tasks
    that use the Fargate launch type. All tasks in the set must have the same value."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """Details on a load balancer that are used with a task set."""

    service_registries: Optional[list[ServiceRegistry]] = Field(default=UNSET, alias="serviceRegistries")
    """The details for the service discovery registries to assign to this task set. For more information, see Service
    discovery."""

    scale: Optional[Scale] = UNSET
    stability_status: Optional[StabilityStatusOrStr] = Field(default=UNSET, alias="stabilityStatus")
    """The stability status. This indicates whether the task set has reached a steady state. If the following conditions
    are met, the task set are in STEADY_STATE: The task runningCount is equal to the computedDesiredCount. The
    pendingCount is 0. There are no tasks that are running on container instances in the DRAINING status. All tasks are
    reporting a healthy status from the load balancers, service discovery, and container health checks. If any of those
    conditions aren't met, the stability status returns STABILIZING."""

    stability_status_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stabilityStatusAt")
    """The Unix timestamp for the time when the task set stability status was retrieved."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the task set to help you categorize and organize them. Each tag consists of a key
    and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of tags per
    resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value. Maximum key
    length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your tagging
    schema is used across multiple services and resources, remember that other services may have restrictions on allowed
    characters. Generally allow"""

    fargate_ephemeral_storage: Optional[DeploymentEphemeralStorage] = Field(
        default=UNSET, alias="fargateEphemeralStorage"
    )


class TaskSetDict(TypedDict):
    id: NotRequired[str]
    task_set_arn: NotRequired[str]
    service_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    started_by: NotRequired[str]
    external_id: NotRequired[str]
    status: NotRequired[str]
    task_definition: NotRequired[str]
    computed_desired_count: NotRequired[int]
    pending_count: NotRequired[int]
    running_count: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    launch_type: NotRequired[LaunchTypeTaskSetOrStr]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    platform_version: NotRequired[str]
    platform_family: NotRequired[str]
    network_configuration: NotRequired[NetworkConfigurationDict]
    load_balancers: NotRequired[list[LoadBalancerDict]]
    service_registries: NotRequired[list[ServiceRegistryDict]]
    scale: NotRequired[ScaleDict]
    stability_status: NotRequired[StabilityStatusOrStr]
    stability_status_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    fargate_ephemeral_storage: NotRequired[DeploymentEphemeralStorageDict]
