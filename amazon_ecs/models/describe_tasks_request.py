from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr


class DescribeTasksRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task or tasks to describe. If you
    do not specify a cluster, the default cluster is assumed."""

    tasks: list[str]
    """A list of up to 100 task IDs or full ARN entries."""

    include: Optional[list[IncludeOrStr]] = UNSET
    """Specifies whether you want to see the resource tags for the task. If TAGS is specified, the tags are included in
    the response. If this field is omitted, tags aren't included in the response."""


class DescribeTasksRequestDict(TypedDict):
    cluster: NotRequired[str]
    tasks: list[str]
    include: NotRequired[list[IncludeOrStr]]
