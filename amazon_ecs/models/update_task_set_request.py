from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scale import Scale, ScaleDict


class UpdateTaskSetRequest(SdkBaseModel):
    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task set is
    found in."""

    service: str
    """The short name or full Amazon Resource Name (ARN) of the service that the task set is found in."""

    task_set: str = Field(alias="taskSet")
    """The short name or full Amazon Resource Name (ARN) of the task set to update."""

    scale: Scale


class UpdateTaskSetRequestDict(TypedDict):
    cluster: str
    service: str
    task_set: str
    scale: ScaleDict
