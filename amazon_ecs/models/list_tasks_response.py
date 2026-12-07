from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTasksResponse(SdkBaseModel):
    task_arns: Optional[list[str]] = Field(default=UNSET, alias="taskArns")
    """The list of task ARN entries for the ListTasks request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListTasks request. When the results of a ListTasks request exceed
    maxResults, this value can be used to retrieve the next page of results. This value is null when there are no more
    results to return."""


class ListTasksResponseDict(TypedDict):
    task_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
