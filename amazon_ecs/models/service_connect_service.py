from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_connect_client_alias import ServiceConnectClientAlias, ServiceConnectClientAliasDict
from .service_connect_tls_configuration import ServiceConnectTlsConfiguration, ServiceConnectTlsConfigurationDict
from .timeout_configuration import TimeoutConfiguration, TimeoutConfigurationDict


class ServiceConnectService(SdkBaseModel):
    port_name: str = Field(alias="portName")
    """The portName must match the name of one of the portMappings from all the containers in the task definition of
    this Amazon ECS service."""

    discovery_name: Optional[str] = Field(default=UNSET, alias="discoveryName")
    """The discoveryName is the name of the new Cloud Map service that Amazon ECS creates for this Amazon ECS service.
    This must be unique within the Cloud Map namespace. The name can contain up to 64 characters. The name can include
    lowercase letters, numbers, underscores (_), and hyphens (-). The name can't start with a hyphen. If the
    discoveryName isn't specified, the port mapping name from the task definition is used in portName.namespace."""

    client_aliases: Optional[list[ServiceConnectClientAlias]] = Field(default=UNSET, alias="clientAliases")
    """The list of client aliases for this Service Connect service. You use these to assign names that can be used by
    client applications. The maximum number of client aliases that you can have in this list is 1. Each alias
    ("endpoint") is a fully-qualified name and port number that other Amazon ECS tasks ("clients") can use to connect to
    this service. Each name and port mapping must be unique within the namespace. For each ServiceConnectService, you
    must provide at least one clientAlias with one port."""

    ingress_port_override: Optional[int] = Field(default=UNSET, alias="ingressPortOverride")
    """The port number for the Service Connect proxy to listen on. Use the value of this field to bypass the proxy for
    traffic on the port number specified in the named portMapping in the task definition of this application, and then
    use it in your VPC security groups to allow traffic into the proxy for this Amazon ECS service. In awsvpc mode and
    Fargate, the default value is the container port number. The container port number is in the portMapping in the task
    definition. In bridge mode, the default value is the ephemeral port of the Service Connect proxy."""

    timeout: Optional[TimeoutConfiguration] = UNSET
    tls: Optional[ServiceConnectTlsConfiguration] = UNSET


class ServiceConnectServiceDict(TypedDict):
    port_name: str
    discovery_name: NotRequired[str]
    client_aliases: NotRequired[list[ServiceConnectClientAliasDict]]
    ingress_port_override: NotRequired[int]
    timeout: NotRequired[TimeoutConfigurationDict]
    tls: NotRequired[ServiceConnectTlsConfigurationDict]
