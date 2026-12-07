from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTaskSetRequest(SdkBaseModel):
    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task set found
    in to delete."""

    service: str
    """The short name or full Amazon Resource Name (ARN) of the service that hosts the task set to delete."""

    task_set: str = Field(alias="taskSet")
    """The task set ID or full Amazon Resource Name (ARN) of the task set to delete."""

    force: Optional[bool] = UNSET
    """If true, you can delete a task set even if it hasn't been scaled down to zero."""


class DeleteTaskSetRequestDict(TypedDict):
    cluster: str
    service: str
    task_set: str
    force: NotRequired[bool]
