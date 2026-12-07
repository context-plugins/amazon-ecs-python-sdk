from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_amazon_ec2_container_service_container_instances_api import (
    IncludeAmazonEc2ContainerServiceContainerInstancesApiOrStr,
)


class DescribeContainerInstancesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instances to describe.
    If you do not specify a cluster, the default cluster is assumed. This parameter is required if the container
    instance or container instances you are describing were launched in any cluster other than the default cluster."""

    container_instances: list[str] = Field(alias="containerInstances")
    """A list of up to 100 container instance IDs or full Amazon Resource Name (ARN) entries."""

    include: Optional[list[IncludeAmazonEc2ContainerServiceContainerInstancesApiOrStr]] = UNSET
    """Specifies whether you want to see the resource tags for the container instance. If TAGS is specified, the tags
    are included in the response. If CONTAINER_INSTANCE_HEALTH is specified, the container instance health is included
    in the response. If this field is omitted, tags and container instance health status aren't included in the
    response."""


class DescribeContainerInstancesRequestDict(TypedDict):
    cluster: NotRequired[str]
    container_instances: list[str]
    include: NotRequired[list[IncludeAmazonEc2ContainerServiceContainerInstancesApiOrStr]]
