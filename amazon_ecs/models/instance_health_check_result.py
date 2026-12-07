from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_ec2_container_service_container_instances_api import (
    StatusAmazonEc2ContainerServiceContainerInstancesApiOrStr,
)
from .enums.type_amazon_ec2_container_service_container_instances_api import (
    TypeAmazonEc2ContainerServiceContainerInstancesApiOrStr,
)


class InstanceHealthCheckResult(SdkBaseModel):
    type_: Optional[TypeAmazonEc2ContainerServiceContainerInstancesApiOrStr] = Field(default=UNSET, alias="type")
    """The type of container instance health status that was verified."""

    status: Optional[StatusAmazonEc2ContainerServiceContainerInstancesApiOrStr] = UNSET
    """The container instance health status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the container instance health status."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The Unix timestamp for when the container instance health status was last updated."""

    last_status_change: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChange")
    """The Unix timestamp for when the container instance health status last changed."""


class InstanceHealthCheckResultDict(TypedDict):
    type_: NotRequired[TypeAmazonEc2ContainerServiceContainerInstancesApiOrStr]
    status: NotRequired[StatusAmazonEc2ContainerServiceContainerInstancesApiOrStr]
    status_reason: NotRequired[str]
    last_updated: NotRequired[RFC3339DateTime]
    last_status_change: NotRequired[RFC3339DateTime]
