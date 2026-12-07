from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported
    resources are Amazon ECS tasks, services, task definitions, clusters, and container instances."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
