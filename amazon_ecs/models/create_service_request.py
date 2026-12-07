from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .deployment_configuration import DeploymentConfiguration, DeploymentConfigurationDict
from .deployment_controller import DeploymentController, DeploymentControllerDict
from .enums.availability_zone_rebalancing import AvailabilityZoneRebalancingOrStr
from .enums.launch_type import LaunchTypeOrStr
from .enums.propagate_tags import PropagateTagsOrStr
from .enums.scheduling_strategy import SchedulingStrategyOrStr
from .gateway_connector import GatewayConnector, GatewayConnectorDict
from .load_balancer import LoadBalancer, LoadBalancerDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .placement_constraint import PlacementConstraint, PlacementConstraintDict
from .placement_strategy import PlacementStrategy, PlacementStrategyDict
from .service_connect_configuration import ServiceConnectConfiguration, ServiceConnectConfigurationDict
from .service_registry import ServiceRegistry, ServiceRegistryDict
from .service_volume_configuration import ServiceVolumeConfiguration, ServiceVolumeConfigurationDict
from .tag_model import TagModel, TagModelDict
from .vpc_lattice_configuration import VpcLatticeConfiguration, VpcLatticeConfigurationDict


class CreateServiceRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that you run your service on. If you do not
    specify a cluster, the default cluster is assumed."""

    service_name: str = Field(alias="serviceName")
    """The name of your service. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are
    allowed. Service names must be unique within a cluster, but you can have similarly named services in multiple
    clusters within a Region or across multiple Regions."""

    task_definition: Optional[str] = Field(default=UNSET, alias="taskDefinition")
    """The family and revision (family:revision) or full ARN of the task definition to run in your service. If a
    revision isn't specified, the latest ACTIVE revision is used. A task definition must be specified if the service
    uses either the ECS or CODE_DEPLOY deployment controllers. For more information about deployment types, see Amazon
    ECS deployment types."""

    availability_zone_rebalancing: Optional[AvailabilityZoneRebalancingOrStr] = Field(
        default=UNSET, alias="availabilityZoneRebalancing"
    )
    """Indicates whether to use Availability Zone rebalancing for the service. For more information, see Balancing an
    Amazon ECS service across Availability Zones in the Amazon Elastic Container Service Developer Guide . The default
    behavior of AvailabilityZoneRebalancing differs between create and update requests: For create service requests,
    when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults the value to ENABLED. For update
    service requests, when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults to the existing
    service’s AvailabilityZoneRebalanc"""

    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """A load balancer object representing the load balancers to use with your service. For more information, see
    Service load balancing in the Amazon Elastic Container Service Developer Guide. If the service uses the ECS
    deployment controller and using either an Application Load Balancer or Network Load Balancer, you must specify one
    or more target group ARNs to attach to the service. The service-linked role is required for services that use
    multiple target groups. For more information, see Using service-linked roles for Amazon ECS in the Amazon Elastic
    Container Service Developer Guide. If the serv"""

    service_registries: Optional[list[ServiceRegistry]] = Field(default=UNSET, alias="serviceRegistries")
    """The details of the service discovery registry to associate with this service. For more information, see Service
    discovery. Each service may be associated with one service registry. Multiple service registries for each service
    isn't supported."""

    desired_count: Optional[int] = Field(default=UNSET, alias="desiredCount")
    """The number of instantiations of the specified task definition to place and keep running in your service. This is
    required if schedulingStrategy is REPLICA or isn't specified. If schedulingStrategy is DAEMON then this isn't
    required."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive.
    Up to 36 ASCII characters in the range of 33-126 (inclusive) are allowed."""

    launch_type: Optional[LaunchTypeOrStr] = Field(default=UNSET, alias="launchType")
    """The infrastructure that you run your service on. For more information, see Amazon ECS launch types in the Amazon
    Elastic Container Service Developer Guide. If you want to use Amazon ECS Managed Instances, you must use the
    capacityProviderStrategy request parameter and omit the launchType request parameter. The FARGATE launch type runs
    your tasks on Fargate On-Demand infrastructure. Fargate Spot infrastructure is available for use but a capacity
    provider strategy must be used. For more information, see Fargate capacity providers in the Amazon ECS Developer
    Guide. The EC2 launch type runs your t"""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The capacity provider strategy to use for the service. If you want to use Amazon ECS Managed Instances, you must
    use the capacityProviderStrategy request parameter and omit the launchType request parameter. If a
    capacityProviderStrategy is specified, the launchType parameter must be omitted. If no capacityProviderStrategy or
    launchType is specified, the defaultCapacityProviderStrategy for the cluster is used. A capacity provider strategy
    can contain a maximum of 20 capacity providers."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The platform version that your tasks in the service are running on. A platform version is specified only for
    tasks using the Fargate launch type. If one isn't specified, the LATEST platform version is used. For more
    information, see Fargate platform versions in the Amazon Elastic Container Service Developer Guide."""

    role: Optional[str] = UNSET
    """The name or full Amazon Resource Name (ARN) of the IAM role that allows Amazon ECS to make calls to your load
    balancer on your behalf. This parameter is only permitted if you are using a load balancer with your service and
    your task definition doesn't use the awsvpc network mode. If you specify the role parameter, you must also specify a
    load balancer object with the loadBalancers parameter. If your account has already created the Amazon ECS
    service-linked role, that role is used for your service unless you specify a role here. The service-linked role is
    required if your task definition uses t"""

    deployment_configuration: Optional[DeploymentConfiguration] = Field(default=UNSET, alias="deploymentConfiguration")
    placement_constraints: Optional[list[PlacementConstraint]] = Field(default=UNSET, alias="placementConstraints")
    """An array of placement constraint objects to use for tasks in your service. You can specify a maximum of 10
    constraints for each task. This limit includes constraints in the task definition and those specified at runtime."""

    placement_strategy: Optional[list[PlacementStrategy]] = Field(default=UNSET, alias="placementStrategy")
    """The placement strategy objects to use for tasks in your service. You can specify a maximum of 5 strategy rules
    for each service."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    health_check_grace_period_seconds: Optional[int] = Field(default=UNSET, alias="healthCheckGracePeriodSeconds")
    """The period of time, in seconds, that the Amazon ECS service scheduler ignores unhealthy Elastic Load Balancing,
    VPC Lattice, and container health checks after a task has first started. If you do not specify a health check grace
    period value, the default value of 0 is used. If you do not use any of the health checks, then
    healthCheckGracePeriodSeconds is unused. If your service has more running tasks than desired, unhealthy tasks in the
    grace period might be stopped to reach the desired count."""

    scheduling_strategy: Optional[SchedulingStrategyOrStr] = Field(default=UNSET, alias="schedulingStrategy")
    """The scheduling strategy to use for the service. For more information, see Services. There are two service
    scheduler strategies available: REPLICA-The replica scheduling strategy places and maintains the desired number of
    tasks across your cluster. By default, the service scheduler spreads tasks across Availability Zones. You can use
    task placement strategies and constraints to customize task placement decisions. This scheduler strategy is required
    if the service uses the CODE_DEPLOY or EXTERNAL deployment controller types. DAEMON-The daemon scheduling strategy
    deploys exactly one task on each"""

    deployment_controller: Optional[DeploymentController] = Field(default=UNSET, alias="deploymentController")
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the service to help you categorize and organize them. Each tag consists of a key
    and an optional value, both of which you define. When a service is deleted, the tags are deleted as well. The
    following basic restrictions apply to tags: Maximum number of tags per resource - 50 For each resource, each tag key
    must be unique, and each tag key can have only one value. Maximum key length - 128 Unicode characters in UTF-8
    Maximum value length - 256 Unicode characters in UTF-8 If your tagging schema is used across multiple services and
    resources, remember that other serv"""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Specifies whether to turn on Amazon ECS managed tags for the tasks within the service. For more information, see
    Tagging your Amazon ECS resources in the Amazon Elastic Container Service Developer Guide. When you use Amazon ECS
    managed tags, you must set the propagateTags request parameter."""

    propagate_tags: Optional[PropagateTagsOrStr] = Field(default=UNSET, alias="propagateTags")
    """Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags
    aren't propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task
    creation, use the TagResource API action. You must set this to a value other than NONE when you use Cost Explorer.
    For more information, see Amazon ECS usage reports in the Amazon Elastic Container Service Developer Guide. The
    default is NONE."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """Determines whether the execute command functionality is turned on for the service. If true, this enables execute
    command functionality on all containers in the service tasks."""

    service_connect_configuration: Optional[ServiceConnectConfiguration] = Field(
        default=UNSET, alias="serviceConnectConfiguration"
    )
    volume_configurations: Optional[list[ServiceVolumeConfiguration]] = Field(
        default=UNSET, alias="volumeConfigurations"
    )
    """The configuration for a volume specified in the task definition as a volume that is configured at launch time.
    Currently, the only supported volume type is an Amazon EBS volume."""

    vpc_lattice_configurations: Optional[list[VpcLatticeConfiguration]] = Field(
        default=UNSET, alias="vpcLatticeConfigurations"
    )
    """The VPC Lattice configuration for the service being created."""

    gateway_connectors: Optional[list[GatewayConnector]] = Field(default=UNSET, alias="gatewayConnectors")
    """The gateway connectors that attach the service to a gateway ingress path. You can specify at most one gateway
    connector."""

    monitoring: Optional[MonitoringConfiguration] = UNSET


class CreateServiceRequestDict(TypedDict):
    cluster: NotRequired[str]
    service_name: str
    task_definition: NotRequired[str]
    availability_zone_rebalancing: NotRequired[AvailabilityZoneRebalancingOrStr]
    load_balancers: NotRequired[list[LoadBalancerDict]]
    service_registries: NotRequired[list[ServiceRegistryDict]]
    desired_count: NotRequired[int]
    client_token: NotRequired[str]
    launch_type: NotRequired[LaunchTypeOrStr]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    platform_version: NotRequired[str]
    role: NotRequired[str]
    deployment_configuration: NotRequired[DeploymentConfigurationDict]
    placement_constraints: NotRequired[list[PlacementConstraintDict]]
    placement_strategy: NotRequired[list[PlacementStrategyDict]]
    network_configuration: NotRequired[NetworkConfigurationDict]
    health_check_grace_period_seconds: NotRequired[int]
    scheduling_strategy: NotRequired[SchedulingStrategyOrStr]
    deployment_controller: NotRequired[DeploymentControllerDict]
    tags: NotRequired[list[TagModelDict]]
    enable_ecs_managed_tags: NotRequired[bool]
    propagate_tags: NotRequired[PropagateTagsOrStr]
    enable_execute_command: NotRequired[bool]
    service_connect_configuration: NotRequired[ServiceConnectConfigurationDict]
    volume_configurations: NotRequired[list[ServiceVolumeConfigurationDict]]
    vpc_lattice_configurations: NotRequired[list[VpcLatticeConfigurationDict]]
    gateway_connectors: NotRequired[list[GatewayConnectorDict]]
    monitoring: NotRequired[MonitoringConfigurationDict]
