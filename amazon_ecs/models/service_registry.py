from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceRegistry(SdkBaseModel):
    registry_arn: Optional[str] = Field(default=UNSET, alias="registryArn")
    """The Amazon Resource Name (ARN) of the service registry. The currently supported service registry is Cloud Map.
    For more information, see CreateService."""

    port: Optional[int] = UNSET
    """The port value used if your service discovery service specified an SRV record. This field might be used if both
    the awsvpc network mode and SRV records are used."""

    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The container name value to be used for your service discovery service. It's already specified in the task
    definition. If the task definition that your service task specifies uses the bridge or host network mode, you must
    specify a containerName and containerPort combination from the task definition. If the task definition that your
    service task specifies uses the awsvpc network mode and a type SRV DNS record is used, you must specify either a
    containerName and containerPort combination or a port value. However, you can't specify both."""

    container_port: Optional[int] = Field(default=UNSET, alias="containerPort")
    """The port value to be used for your service discovery service. It's already specified in the task definition. If
    the task definition your service task specifies uses the bridge or host network mode, you must specify a
    containerName and containerPort combination from the task definition. If the task definition your service task
    specifies uses the awsvpc network mode and a type SRV DNS record is used, you must specify either a containerName
    and containerPort combination or a port value. However, you can't specify both."""


class ServiceRegistryDict(TypedDict):
    registry_arn: NotRequired[str]
    port: NotRequired[int]
    container_name: NotRequired[str]
    container_port: NotRequired[int]
