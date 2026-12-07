from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr


class DescribeTaskDefinitionRequest(SdkBaseModel):
    task_definition: str = Field(alias="taskDefinition")
    """The family for the latest ACTIVE revision, family and revision (family:revision) for a specific revision in the
    family, or full Amazon Resource Name (ARN) of the task definition to describe."""

    include: Optional[list[IncludeOrStr]] = UNSET
    """Determines whether to see the resource tags for the task definition. If TAGS is specified, the tags are included
    in the response. If this field is omitted, tags aren't included in the response."""


class DescribeTaskDefinitionRequestDict(TypedDict):
    task_definition: str
    include: NotRequired[list[IncludeOrStr]]
