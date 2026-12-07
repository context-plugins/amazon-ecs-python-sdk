from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceConnectServiceResource(SdkBaseModel):
    discovery_name: Optional[str] = Field(default=UNSET, alias="discoveryName")
    """The discovery name of this Service Connect resource. The discoveryName is the name of the new Cloud Map service
    that Amazon ECS creates for this Amazon ECS service. This must be unique within the Cloud Map namespace. The name
    can contain up to 64 characters. The name can include lowercase letters, numbers, underscores (_), and hyphens (-).
    The name can't start with a hyphen. If the discoveryName isn't specified, the port mapping name from the task
    definition is used in portName.namespace."""

    discovery_arn: Optional[str] = Field(default=UNSET, alias="discoveryArn")
    """The Amazon Resource Name (ARN) for the service in Cloud Map that matches the discovery name for this Service
    Connect resource. You can use this ARN in other integrations with Cloud Map. However, Service Connect can't ensure
    connectivity outside of Amazon ECS."""


class ServiceConnectServiceResourceDict(TypedDict):
    discovery_name: NotRequired[str]
    discovery_arn: NotRequired[str]
