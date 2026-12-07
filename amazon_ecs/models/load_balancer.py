from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_configuration import AdvancedConfiguration, AdvancedConfigurationDict


class LoadBalancer(SdkBaseModel):
    target_group_arn: Optional[str] = Field(default=UNSET, alias="targetGroupArn")
    """The full Amazon Resource Name (ARN) of the Elastic Load Balancing target group or groups associated with a
    service or task set. A target group ARN is only specified when using an Application Load Balancer or Network Load
    Balancer. For services using the ECS deployment controller, you can specify one or multiple target groups. For more
    information, see Registering multiple target groups with a service in the Amazon Elastic Container Service Developer
    Guide. For services using the CODE_DEPLOY deployment controller, you're required to define two target groups for the
    load balancer. For more infor"""

    load_balancer_name: Optional[str] = Field(default=UNSET, alias="loadBalancerName")
    """The name of the load balancer to associate with the Amazon ECS service or task set. If you are using an
    Application Load Balancer or a Network Load Balancer the load balancer name parameter should be omitted."""

    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container (as it appears in a container definition) to associate with the load balancer. You need
    to specify the container name when configuring the target group for an Amazon ECS load balancer."""

    container_port: Optional[int] = Field(default=UNSET, alias="containerPort")
    """The port on the container to associate with the load balancer. This port must correspond to a containerPort in
    the task definition the tasks in the service are using. For tasks that use the EC2 launch type, the container
    instance they're launched on must allow ingress traffic on the hostPort of the port mapping."""

    advanced_configuration: Optional[AdvancedConfiguration] = Field(default=UNSET, alias="advancedConfiguration")


class LoadBalancerDict(TypedDict):
    target_group_arn: NotRequired[str]
    load_balancer_name: NotRequired[str]
    container_name: NotRequired[str]
    container_port: NotRequired[int]
    advanced_configuration: NotRequired[AdvancedConfigurationDict]
