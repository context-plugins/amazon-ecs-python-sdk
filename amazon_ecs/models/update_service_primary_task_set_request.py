from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateServicePrimaryTaskSetRequest(SdkBaseModel):
    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task set exists
    in."""

    service: str
    """The short name or full Amazon Resource Name (ARN) of the service that the task set exists in."""

    primary_task_set: str = Field(alias="primaryTaskSet")
    """The short name or full Amazon Resource Name (ARN) of the task set to set as the primary task set in the
    deployment."""


class UpdateServicePrimaryTaskSetRequestDict(TypedDict):
    cluster: str
    service: str
    primary_task_set: str
