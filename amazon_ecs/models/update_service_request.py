from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .deployment_configuration import DeploymentConfiguration, DeploymentConfigurationDict
from .deployment_controller import DeploymentController, DeploymentControllerDict
from .enums.availability_zone_rebalancing import AvailabilityZoneRebalancingOrStr
from .enums.propagate_tags_update_service_request import PropagateTagsUpdateServiceRequestOrStr
from .gateway_connector import GatewayConnector, GatewayConnectorDict
from .load_balancer import LoadBalancer, LoadBalancerDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .placement_constraint import PlacementConstraint, PlacementConstraintDict
from .placement_strategy import PlacementStrategy, PlacementStrategyDict
from .service_connect_configuration import ServiceConnectConfiguration, ServiceConnectConfigurationDict
from .service_registry import ServiceRegistry, ServiceRegistryDict
from .service_volume_configuration import ServiceVolumeConfiguration, ServiceVolumeConfigurationDict
from .vpc_lattice_configuration import VpcLatticeConfiguration, VpcLatticeConfigurationDict


class UpdateServiceRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that your service runs on. If you do not specify
    a cluster, the default cluster is assumed. You can't change the cluster name."""

    service: str
    """The name of the service to update."""

    desired_count: Optional[int] = Field(default=UNSET, alias="desiredCount")
    """The number of instantiations of the task to place and keep running in your service. This parameter doesn't
    trigger a new service deployment."""

    task_definition: Optional[str] = Field(default=UNSET, alias="taskDefinition")
    """The family and revision (family:revision) or full ARN of the task definition to run in your service. If a
    revision is not specified, the latest ACTIVE revision is used. If you modify the task definition with UpdateService,
    Amazon ECS spawns a task with the new version of the task definition and then stops an old task after the new
    version is running. This parameter triggers a new service deployment."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The details of a capacity provider strategy. You can set a capacity provider when you create a cluster, run a
    task, or update a service. If you want to use Amazon ECS Managed Instances, you must use the
    capacityProviderStrategy request parameter. When you use Fargate, the capacity providers are FARGATE or
    FARGATE_SPOT. When you use Amazon EC2, the capacity providers are Auto Scaling groups. You can change capacity
    providers for rolling deployments and blue/green deployments. The following list provides the valid transitions:
    Update the Fargate launch type to an Auto Scaling group capacity prov"""

    deployment_configuration: Optional[DeploymentConfiguration] = Field(default=UNSET, alias="deploymentConfiguration")
    availability_zone_rebalancing: Optional[AvailabilityZoneRebalancingOrStr] = Field(
        default=UNSET, alias="availabilityZoneRebalancing"
    )
    """Indicates whether to use Availability Zone rebalancing for the service. For more information, see Balancing an
    Amazon ECS service across Availability Zones in the Amazon Elastic Container Service Developer Guide . The default
    behavior of AvailabilityZoneRebalancing differs between create and update requests: For create service requests,
    when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults the value to ENABLED. For update
    service requests, when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults to the existing
    service’s AvailabilityZoneRebalanc"""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    placement_constraints: Optional[list[PlacementConstraint]] = Field(default=UNSET, alias="placementConstraints")
    """An array of task placement constraint objects to update the service to use. If no value is specified, the
    existing placement constraints for the service will remain unchanged. If this value is specified, it will override
    any existing placement constraints defined for the service. To remove all existing placement constraints, specify an
    empty array. You can specify a maximum of 10 constraints for each task. This limit includes constraints in the task
    definition and those specified at runtime. This parameter doesn't trigger a new service deployment."""

    placement_strategy: Optional[list[PlacementStrategy]] = Field(default=UNSET, alias="placementStrategy")
    """The task placement strategy objects to update the service to use. If no value is specified, the existing
    placement strategy for the service will remain unchanged. If this value is specified, it will override the existing
    placement strategy defined for the service. To remove an existing placement strategy, specify an empty object. You
    can specify a maximum of five strategy rules for each service. This parameter doesn't trigger a new service
    deployment."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The platform version that your tasks in the service run on. A platform version is only specified for tasks using
    the Fargate launch type. If a platform version is not specified, the LATEST platform version is used. For more
    information, see Fargate Platform Versions in the Amazon Elastic Container Service Developer Guide. This parameter
    triggers a new service deployment."""

    force_new_deployment: Optional[bool] = Field(default=UNSET, alias="forceNewDeployment")
    """Determines whether to force a new deployment of the service. By default, deployments aren't forced. You can use
    this option to start a new deployment with no service definition changes. For example, you can update a service's
    tasks to use a newer Docker image with the same image/tag combination (my_image:latest) or to roll Fargate tasks
    onto a newer platform version."""

    health_check_grace_period_seconds: Optional[int] = Field(default=UNSET, alias="healthCheckGracePeriodSeconds")
    """The period of time, in seconds, that the Amazon ECS service scheduler ignores unhealthy Elastic Load Balancing,
    VPC Lattice, and container health checks after a task has first started. If you don't specify a health check grace
    period value, the default value of 0 is used. If you don't use any of the health checks, then
    healthCheckGracePeriodSeconds is unused. If your service's tasks take a while to start and respond to health checks,
    you can specify a health check grace period of up to 2,147,483,647 seconds (about 69 years). During that time, the
    Amazon ECS service scheduler ignores health che"""

    deployment_controller: Optional[DeploymentController] = Field(default=UNSET, alias="deploymentController")
    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """If true, this enables execute command functionality on all task containers. If you do not want to override the
    value that was set when the service was created, you can set this to null when performing this action. This
    parameter doesn't trigger a new service deployment."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Determines whether to turn on Amazon ECS managed tags for the tasks in the service. For more information, see
    Tagging Your Amazon ECS Resources in the Amazon Elastic Container Service Developer Guide. Only tasks launched after
    the update will reflect the update. To update the tags on all tasks, set forceNewDeployment to true, so that Amazon
    ECS starts new tasks with the updated tags. This parameter doesn't trigger a new service deployment."""

    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """You must have a service-linked role when you update this property A list of Elastic Load Balancing load balancer
    objects. It contains the load balancer name, the container name, and the container port to access from the load
    balancer. The container name is as it appears in a container definition. When you add, update, or remove a load
    balancer configuration, Amazon ECS starts new tasks with the updated Elastic Load Balancing configuration, and then
    stops the old tasks when the new tasks are running. For services that use rolling updates, you can add, update, or
    remove Elastic Load Balancing ta"""

    propagate_tags: Optional[PropagateTagsUpdateServiceRequestOrStr] = Field(default=UNSET, alias="propagateTags")
    """Determines whether to propagate the tags from the task definition or the service to the task. If no value is
    specified, the tags aren't propagated. Only tasks launched after the update will reflect the update. To update the
    tags on all tasks, set forceNewDeployment to true, so that Amazon ECS starts new tasks with the updated tags. This
    parameter doesn't trigger a new service deployment."""

    service_registries: Optional[list[ServiceRegistry]] = Field(default=UNSET, alias="serviceRegistries")
    """You must have a service-linked role when you update this property. For more information about the role see the
    CreateService request parameter role . The details for the service discovery registries to assign to this service.
    For more information, see Service Discovery. When you add, update, or remove the service registries configuration,
    Amazon ECS starts new tasks with the updated service registries configuration, and then stops the old tasks when the
    new tasks are running. You can remove existing serviceRegistries by passing an empty list. This parameter triggers a
    new service deployment."""

    service_connect_configuration: Optional[ServiceConnectConfiguration] = Field(
        default=UNSET, alias="serviceConnectConfiguration"
    )
    volume_configurations: Optional[list[ServiceVolumeConfiguration]] = Field(
        default=UNSET, alias="volumeConfigurations"
    )
    """The details of the volume that was configuredAtLaunch. You can configure the size, volumeType, IOPS, throughput,
    snapshot and encryption in ServiceManagedEBSVolumeConfiguration. The name of the volume must match the name from the
    task definition. If set to null, no new deployment is triggered. Otherwise, if this configuration differs from the
    existing one, it triggers a new deployment. This parameter triggers a new service deployment."""

    vpc_lattice_configurations: Optional[list[VpcLatticeConfiguration]] = Field(
        default=UNSET, alias="vpcLatticeConfigurations"
    )
    """An object representing the VPC Lattice configuration for the service being updated. This parameter triggers a new
    service deployment."""

    gateway_connectors: Optional[list[GatewayConnector]] = Field(default=UNSET, alias="gatewayConnectors")
    """The updated set of gateway connectors that connect the service to a gateway ingress path. A service supports no
    more than one gateway connector."""

    monitoring: Optional[MonitoringConfiguration] = UNSET


class UpdateServiceRequestDict(TypedDict):
    cluster: NotRequired[str]
    service: str
    desired_count: NotRequired[int]
    task_definition: NotRequired[str]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    deployment_configuration: NotRequired[DeploymentConfigurationDict]
    availability_zone_rebalancing: NotRequired[AvailabilityZoneRebalancingOrStr]
    network_configuration: NotRequired[NetworkConfigurationDict]
    placement_constraints: NotRequired[list[PlacementConstraintDict]]
    placement_strategy: NotRequired[list[PlacementStrategyDict]]
    platform_version: NotRequired[str]
    force_new_deployment: NotRequired[bool]
    health_check_grace_period_seconds: NotRequired[int]
    deployment_controller: NotRequired[DeploymentControllerDict]
    enable_execute_command: NotRequired[bool]
    enable_ecs_managed_tags: NotRequired[bool]
    load_balancers: NotRequired[list[LoadBalancerDict]]
    propagate_tags: NotRequired[PropagateTagsUpdateServiceRequestOrStr]
    service_registries: NotRequired[list[ServiceRegistryDict]]
    service_connect_configuration: NotRequired[ServiceConnectConfigurationDict]
    volume_configurations: NotRequired[list[ServiceVolumeConfigurationDict]]
    vpc_lattice_configurations: NotRequired[list[VpcLatticeConfigurationDict]]
    gateway_connectors: NotRequired[list[GatewayConnectorDict]]
    monitoring: NotRequired[MonitoringConfigurationDict]
