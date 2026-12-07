from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .enums.launch_type_amazon_ec2_container_service_task_set_api import (
    LaunchTypeAmazonEc2ContainerServiceTaskSetApiOrStr,
)
from .load_balancer import LoadBalancer, LoadBalancerDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .scale import Scale, ScaleDict
from .service_registry import ServiceRegistry, ServiceRegistryDict
from .tag_model import TagModel, TagModelDict


class CreateTaskSetRequest(SdkBaseModel):
    service: str
    """The short name or full Amazon Resource Name (ARN) of the service to create the task set in."""

    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service to create the task set
    in."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """An optional non-unique tag that identifies this task set in external systems. If the task set is associated with
    a service discovery registry, the tasks in this task set will have the ECS_TASK_SET_EXTERNAL_ID Cloud Map attribute
    set to the provided value."""

    task_definition: str = Field(alias="taskDefinition")
    """The task definition for the tasks in the task set to use. If a revision isn't specified, the latest ACTIVE
    revision is used."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """A load balancer object representing the load balancer to use with the task set. The supported load balancer types
    are either an Application Load Balancer or a Network Load Balancer."""

    service_registries: Optional[list[ServiceRegistry]] = Field(default=UNSET, alias="serviceRegistries")
    """The details of the service discovery registries to assign to this task set. For more information, see Service
    discovery."""

    launch_type: Optional[LaunchTypeAmazonEc2ContainerServiceTaskSetApiOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type that new tasks in the task set uses. For more information, see Amazon ECS launch types in the
    Amazon Elastic Container Service Developer Guide. If a launchType is specified, the capacityProviderStrategy
    parameter must be omitted."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="capacityProviderStrategy"
    )
    """The capacity provider strategy to use for the task set. A capacity provider strategy consists of one or more
    capacity providers along with the base and weight to assign to them. A capacity provider must be associated with the
    cluster to be used in a capacity provider strategy. The PutClusterCapacityProviders API is used to associate a
    capacity provider with a cluster. Only capacity providers with an ACTIVE or UPDATING status can be used. If a
    capacityProviderStrategy is specified, the launchType parameter must be omitted. If no capacityProviderStrategy or
    launchType is specified, the defaultCa"""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The platform version that the tasks in the task set uses. A platform version is specified only for tasks using
    the Fargate launch type. If one isn't specified, the LATEST platform version is used."""

    scale: Optional[Scale] = UNSET
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive.
    Up to 36 ASCII characters in the range of 33-126 (inclusive) are allowed."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the task set to help you categorize and organize them. Each tag consists of a key
    and an optional value. You define both. When a service is deleted, the tags are deleted. The following basic
    restrictions apply to tags: Maximum number of tags per resource - 50 For each resource, each tag key must be unique,
    and each tag key can have only one value. Maximum key length - 128 Unicode characters in UTF-8 Maximum value length
    - 256 Unicode characters in UTF-8 If your tagging schema is used across multiple services and resources, remember
    that other services may have re"""


class CreateTaskSetRequestDict(TypedDict):
    service: str
    cluster: str
    external_id: NotRequired[str]
    task_definition: str
    network_configuration: NotRequired[NetworkConfigurationDict]
    load_balancers: NotRequired[list[LoadBalancerDict]]
    service_registries: NotRequired[list[ServiceRegistryDict]]
    launch_type: NotRequired[LaunchTypeAmazonEc2ContainerServiceTaskSetApiOrStr]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    platform_version: NotRequired[str]
    scale: NotRequired[ScaleDict]
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
