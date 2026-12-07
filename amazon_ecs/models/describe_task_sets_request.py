from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr


class DescribeTaskSetsRequest(SdkBaseModel):
    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task sets exist
    in."""

    service: str
    """The short name or full Amazon Resource Name (ARN) of the service that the task sets exist in."""

    task_sets: Optional[list[str]] = Field(default=UNSET, alias="taskSets")
    """The ID or full Amazon Resource Name (ARN) of task sets to describe."""

    include: Optional[list[IncludeOrStr]] = UNSET
    """Specifies whether to see the resource tags for the task set. If TAGS is specified, the tags are included in the
    response. If this field is omitted, tags aren't included in the response."""


class DescribeTaskSetsRequestDict(TypedDict):
    cluster: str
    service: str
    task_sets: NotRequired[list[str]]
    include: NotRequired[list[IncludeOrStr]]
