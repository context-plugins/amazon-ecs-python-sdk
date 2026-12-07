from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to delete tags from. Currently, the supported resources are Amazon
    ECS capacity providers, tasks, services, task definitions, clusters, and container instances."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The keys of the tags to be removed."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
