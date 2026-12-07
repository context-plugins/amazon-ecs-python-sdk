from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .protected_task import ProtectedTask, ProtectedTaskDict


class UpdateTaskProtectionResponse(SdkBaseModel):
    protected_tasks: Optional[list[ProtectedTask]] = Field(default=UNSET, alias="protectedTasks")
    """A list of tasks with the following information. taskArn: The task ARN. protectionEnabled: The protection status
    of the task. If scale-in protection is turned on for a task, the value is true. Otherwise, it is false.
    expirationDate: The epoch time when protection for the task will expire."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class UpdateTaskProtectionResponseDict(TypedDict):
    protected_tasks: NotRequired[list[ProtectedTaskDict]]
    failures: NotRequired[list[FailureModelDict]]
