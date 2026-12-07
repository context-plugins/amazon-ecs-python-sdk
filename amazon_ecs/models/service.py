from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .deployment import Deployment, DeploymentDict
from .deployment_configuration import DeploymentConfiguration, DeploymentConfigurationDict
from .deployment_controller import DeploymentController, DeploymentControllerDict
from .enums.availability_zone_rebalancing import AvailabilityZoneRebalancingOrStr
from .enums.launch_type_service import LaunchTypeServiceOrStr
from .enums.propagate_tags_service import PropagateTagsServiceOrStr
from .enums.resource_management_type import ResourceManagementTypeOrStr
from .enums.scheduling_strategy_service import SchedulingStrategyServiceOrStr
from .load_balancer import LoadBalancer, LoadBalancerDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .placement_constraint import PlacementConstraint, PlacementConstraintDict
from .placement_strategy import PlacementStrategy, PlacementStrategyDict
from .service_current_revision_summary import ServiceCurrentRevisionSummary, ServiceCurrentRevisionSummaryDict
from .service_event import ServiceEvent, ServiceEventDict
from .service_registry import ServiceRegistry, ServiceRegistryDict
from .tag_model import TagModel, TagModelDict
from .task_set import TaskSet, TaskSetDict


class Service(SdkBaseModel):
    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The ARN that identifies the service. For more information about the ARN format, see Amazon Resource Name (ARN) in
    the Amazon ECS Developer Guide."""

    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of your service. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are
    allowed. Service names must be unique within a cluster. However, you can have similarly named services in multiple
    clusters within a Region or across multiple Regions."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster that hosts the service."""

    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """A list of Elastic Load Balancing load balancer objects. It contains the load balancer name, the container name,
    and the container port to access from the load balancer. The container name is as it appears in a container
    definition."""

    service_registries: Optional[list[ServiceRegistry]] = Field(default=UNSET, alias="serviceRegistries")
    """The details for the service discovery registries to assign to this service. For more information, see Service
    Discovery."""

    status: Optional[str] = UNSET
    """The status of the service. The valid values are ACTIVE, DRAINING, or INACTIVE."""

    desired_count: Optional[int] = Field(default=UNSET, alias="desiredCount")
    """The desired number of instantiations of the task definition to keep running on the service. This value is
    specified when the service is created with CreateService , and it can be modified with UpdateService."""

    running_count: Optional[int] = Field(default=UNSET, alias="runningCount")
    """The number of tasks in the cluster that are in the RUNNING state."""

    pending_count: Optional[int] = Field(default=UNSET, alias="pendingCount")
    """The number of tasks in the cluster that are in the PENDING state."""

    launch_type: Optional[LaunchTypeServiceOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type the service is using. When using the DescribeServices API, this field is omitted if the service
    was created using a capacity provider strategy."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The capacity provider strategy the service uses. When using the DescribeServices API, this field is omitted if
    the service was created using a launch type."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The platform version to run your service on. A platform version is only specified for tasks that are hosted on
    Fargate. If one isn't specified, the LATEST platform version is used. For more information, see Fargate Platform
    Versions in the Amazon Elastic Container Service Developer Guide."""

    platform_family: Optional[str] = Field(default=UNSET, alias="platformFamily")
    """The operating system that your tasks in the service run on. A platform family is specified only for tasks using
    the Fargate launch type. All tasks that run as part of this service must use the same platformFamily value as the
    service (for example, LINUX)."""

    task_definition: Optional[str] = Field(default=UNSET, alias="taskDefinition")
    """The task definition to use for tasks in the service. This value is specified when the service is created with
    CreateService, and it can be modified with UpdateService."""

    deployment_configuration: Optional[DeploymentConfiguration] = Field(default=UNSET, alias="deploymentConfiguration")
    task_sets: Optional[list[TaskSet]] = Field(default=UNSET, alias="taskSets")
    """Information about a set of Amazon ECS tasks in either an CodeDeploy or an EXTERNAL deployment. An Amazon ECS task
    set includes details such as the desired number of tasks, how many tasks are running, and whether the task set
    serves production traffic."""

    deployments: Optional[list[Deployment]] = UNSET
    """The current state of deployments for the service."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM role that's associated with the service. It allows the Amazon ECS container agent to register
    container instances with an Elastic Load Balancing load balancer."""

    events: Optional[list[ServiceEvent]] = UNSET
    """The event stream for your service. A maximum of 100 of the latest events are displayed."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the service was created."""

    current_service_deployment: Optional[str] = Field(default=UNSET, alias="currentServiceDeployment")
    """The ARN of the current service deployment."""

    current_service_revisions: Optional[list[ServiceCurrentRevisionSummary]] = Field(
        default=UNSET, alias="currentServiceRevisions"
    )
    """The list of the service revisions."""

    placement_constraints: Optional[list[PlacementConstraint]] = Field(default=UNSET, alias="placementConstraints")
    """The placement constraints for the tasks in the service."""

    placement_strategy: Optional[list[PlacementStrategy]] = Field(default=UNSET, alias="placementStrategy")
    """The placement strategy that determines how tasks for the service are placed."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    health_check_grace_period_seconds: Optional[int] = Field(default=UNSET, alias="healthCheckGracePeriodSeconds")
    """The period of time, in seconds, that the Amazon ECS service scheduler ignores unhealthy Elastic Load Balancing,
    VPC Lattice, and container health checks after a task has first started. If your service has more running tasks than
    desired, unhealthy tasks in the grace period might be stopped to reach the desired count."""

    scheduling_strategy: Optional[SchedulingStrategyServiceOrStr] = Field(default=UNSET, alias="schedulingStrategy")
    """The scheduling strategy to use for the service. For more information, see Services. There are two service
    scheduler strategies available. REPLICA-The replica scheduling strategy places and maintains the desired number of
    tasks across your cluster. By default, the service scheduler spreads tasks across Availability Zones. You can use
    task placement strategies and constraints to customize task placement decisions. DAEMON-The daemon scheduling
    strategy deploys exactly one task on each active container instance. This task meets all of the task placement
    constraints that you specify in your cluster"""

    deployment_controller: Optional[DeploymentController] = Field(default=UNSET, alias="deploymentController")
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the service to help you categorize and organize them. Each tag consists of a key
    and an optional value. You define bot the key and value. The following basic restrictions apply to tags: Maximum
    number of tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one
    value. Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8
    If your tagging schema is used across multiple services and resources, remember that other services may have
    restrictions on allowed characters."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The principal that created the service."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Determines whether to use Amazon ECS managed tags for the tasks in the service. For more information, see Tagging
    Your Amazon ECS Resources in the Amazon Elastic Container Service Developer Guide."""

    propagate_tags: Optional[PropagateTagsServiceOrStr] = Field(default=UNSET, alias="propagateTags")
    """Determines whether to propagate the tags from the task definition or the service to the task. If no value is
    specified, the tags aren't propagated."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """Determines whether the execute command functionality is turned on for the service. If true, the execute command
    functionality is turned on for all containers in tasks as part of the service."""

    availability_zone_rebalancing: Optional[AvailabilityZoneRebalancingOrStr] = Field(
        default=UNSET, alias="availabilityZoneRebalancing"
    )
    """Indicates whether to use Availability Zone rebalancing for the service. For more information, see Balancing an
    Amazon ECS service across Availability Zones in the Amazon Elastic Container Service Developer Guide . The default
    behavior of AvailabilityZoneRebalancing differs between create and update requests: For create service requests,
    when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults the value to ENABLED. For update
    service requests, when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults to the existing
    service’s AvailabilityZoneRebalanc"""

    resource_management_type: Optional[ResourceManagementTypeOrStr] = Field(
        default=UNSET, alias="resourceManagementType"
    )
    """Identifies whether an ECS Service is an Express Service managed by ECS, or managed by the customer. The valid
    values are ECS and CUSTOMER"""


class ServiceDict(TypedDict):
    service_arn: NotRequired[str]
    service_name: NotRequired[str]
    cluster_arn: NotRequired[str]
    load_balancers: NotRequired[list[LoadBalancerDict]]
    service_registries: NotRequired[list[ServiceRegistryDict]]
    status: NotRequired[str]
    desired_count: NotRequired[int]
    running_count: NotRequired[int]
    pending_count: NotRequired[int]
    launch_type: NotRequired[LaunchTypeServiceOrStr]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    platform_version: NotRequired[str]
    platform_family: NotRequired[str]
    task_definition: NotRequired[str]
    deployment_configuration: NotRequired[DeploymentConfigurationDict]
    task_sets: NotRequired[list[TaskSetDict]]
    deployments: NotRequired[list[DeploymentDict]]
    role_arn: NotRequired[str]
    events: NotRequired[list[ServiceEventDict]]
    created_at: NotRequired[RFC3339DateTime]
    current_service_deployment: NotRequired[str]
    current_service_revisions: NotRequired[list[ServiceCurrentRevisionSummaryDict]]
    placement_constraints: NotRequired[list[PlacementConstraintDict]]
    placement_strategy: NotRequired[list[PlacementStrategyDict]]
    network_configuration: NotRequired[NetworkConfigurationDict]
    health_check_grace_period_seconds: NotRequired[int]
    scheduling_strategy: NotRequired[SchedulingStrategyServiceOrStr]
    deployment_controller: NotRequired[DeploymentControllerDict]
    tags: NotRequired[list[TagModelDict]]
    created_by: NotRequired[str]
    enable_ecs_managed_tags: NotRequired[bool]
    propagate_tags: NotRequired[PropagateTagsServiceOrStr]
    enable_execute_command: NotRequired[bool]
    availability_zone_rebalancing: NotRequired[AvailabilityZoneRebalancingOrStr]
    resource_management_type: NotRequired[ResourceManagementTypeOrStr]
