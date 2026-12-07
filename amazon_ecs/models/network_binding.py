from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_ec2_container_service_operations_api import (
    ProtocolAmazonEc2ContainerServiceOperationsApiOrStr,
)


class NetworkBinding(SdkBaseModel):
    bind_ip: Optional[str] = Field(default=UNSET, alias="bindIP")
    """The IP address that the container is bound to on the container instance."""

    container_port: Optional[int] = Field(default=UNSET, alias="containerPort")
    """The port number on the container that's used with the network binding."""

    host_port: Optional[int] = Field(default=UNSET, alias="hostPort")
    """The port number on the host that's used with the network binding."""

    protocol: Optional[ProtocolAmazonEc2ContainerServiceOperationsApiOrStr] = UNSET
    """The protocol used for the network binding."""

    container_port_range: Optional[str] = Field(default=UNSET, alias="containerPortRange")
    """The port number range on the container that's bound to the dynamically mapped host port range. The following
    rules apply when you specify a containerPortRange: You must use either the bridge network mode or the awsvpc network
    mode. This parameter is available for both the EC2 and Fargate launch types. This parameter is available for both
    the Linux and Windows operating systems. The container instance must have at least version 1.67.0 of the container
    agent and at least version 1.67.0-1 of the ecs-init package You can specify a maximum of 100 port ranges per
    container. You do not specify a host"""

    host_port_range: Optional[str] = Field(default=UNSET, alias="hostPortRange")
    """The port number range on the host that's used with the network binding. This is assigned is assigned by Docker
    and delivered by the Amazon ECS agent."""


class NetworkBindingDict(TypedDict):
    bind_ip: NotRequired[str]
    container_port: NotRequired[int]
    host_port: NotRequired[int]
    protocol: NotRequired[ProtocolAmazonEc2ContainerServiceOperationsApiOrStr]
    container_port_range: NotRequired[str]
    host_port_range: NotRequired[str]
