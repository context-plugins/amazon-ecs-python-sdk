from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .task_definition import TaskDefinition, TaskDefinitionDict


class DescribeTaskDefinitionResponse(SdkBaseModel):
    task_definition: Optional[TaskDefinition] = Field(default=UNSET, alias="taskDefinition")
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that's applied to the task definition to help you categorize and organize them. Each tag consists of
    a key and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of tags
    per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value. Maximum
    key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your tagging
    schema is used across multiple services and resources, remember that other services may have restrictions on allowed
    characters. Generall"""


class DescribeTaskDefinitionResponseDict(TypedDict):
    task_definition: NotRequired[TaskDefinitionDict]
    tags: NotRequired[list[TagModelDict]]
