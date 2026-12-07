from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .task import Task, TaskDict


class RunTaskResponse(SdkBaseModel):
    tasks: Optional[list[Task]] = UNSET
    """A full description of the tasks that were run. The tasks that were successfully placed on your cluster are
    described here."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call. For information about how to address failures, see Service event messages
    and API failure reasons in the Amazon Elastic Container Service Developer Guide."""


class RunTaskResponseDict(TypedDict):
    tasks: NotRequired[list[TaskDict]]
    failures: NotRequired[list[FailureModelDict]]
