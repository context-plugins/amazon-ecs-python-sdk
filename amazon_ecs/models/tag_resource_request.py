from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to add tags to. Currently, the supported resources are Amazon ECS
    capacity providers, tasks, services, task definitions, clusters, and container instances. In order to tag a service
    that has the following ARN format, you need to migrate the service to the long ARN. For more information, see
    Migrate an Amazon ECS short service ARN to a long ARN in the Amazon Elastic Container Service Developer Guide.
    arn:aws:ecs:region:aws_account_id:service/service-name After the migration is complete, the service has the long ARN
    format, as shown below. Use this"""

    tags: list[TagModel]
    """The tags to add to the resource. A tag is an array of key-value pairs. The following basic restrictions apply to
    tags: Maximum number of tags per resource - 50 For each resource, each tag key must be unique, and each tag key can
    have only one value. Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode
    characters in UTF-8 If your tagging schema is used across multiple services and resources, remember that other
    services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces
    representable in UTF-8, and the fo"""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
