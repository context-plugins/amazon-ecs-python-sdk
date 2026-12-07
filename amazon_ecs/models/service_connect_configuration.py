from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_configuration import LogConfiguration, LogConfigurationDict
from .service_connect_access_log_configuration import (
    ServiceConnectAccessLogConfiguration,
    ServiceConnectAccessLogConfigurationDict,
)
from .service_connect_container_configuration import (
    ServiceConnectContainerConfiguration,
    ServiceConnectContainerConfigurationDict,
)
from .service_connect_service import ServiceConnectService, ServiceConnectServiceDict


class ServiceConnectConfiguration(SdkBaseModel):
    enabled: bool
    """Specifies whether to use Service Connect with this service."""

    namespace: Optional[str] = UNSET
    """The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace for use with Service Connect.
    The namespace must be in the same Amazon Web Services Region as the Amazon ECS service and cluster. The type of
    namespace doesn't affect Service Connect. For more information about Cloud Map, see Working with Services in the
    Cloud Map Developer Guide."""

    services: Optional[list[ServiceConnectService]] = UNSET
    """The list of Service Connect service objects. These are names and aliases (also known as endpoints) that are used
    by other Amazon ECS services to connect to this service. This field is not required for a "client" Amazon ECS
    service that's a member of a namespace only to connect to other services within the namespace. An example of this
    would be a frontend application that accepts incoming requests from either a load balancer that's attached to the
    service or by other means. An object selects a port from the task definition, assigns a name for the Cloud Map
    service, and a list of aliases (endpoi"""

    log_configuration: Optional[LogConfiguration] = Field(default=UNSET, alias="logConfiguration")
    access_log_configuration: Optional[ServiceConnectAccessLogConfiguration] = Field(
        default=UNSET, alias="accessLogConfiguration"
    )
    container_configurations: Optional[list[ServiceConnectContainerConfiguration]] = Field(
        default=UNSET, alias="containerConfigurations"
    )
    """The settings for the Service Connect proxy container that Amazon ECS adds to each task in this service. Each
    object in the list sets exactly one setting, and each setting can appear only once in the list. Your changes to
    these settings apply only to tasks that Amazon ECS launches after you update the service. Your running tasks keep
    their existing settings until Amazon ECS replaces them. If you update the serviceConnectConfiguration of your
    service and don't include containerConfigurations, the proxy container settings return to their defaults."""


class ServiceConnectConfigurationDict(TypedDict):
    enabled: bool
    namespace: NotRequired[str]
    services: NotRequired[list[ServiceConnectServiceDict]]
    log_configuration: NotRequired[LogConfigurationDict]
    access_log_configuration: NotRequired[ServiceConnectAccessLogConfigurationDict]
    container_configurations: NotRequired[list[ServiceConnectContainerConfigurationDict]]
