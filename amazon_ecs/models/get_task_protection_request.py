from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTaskProtectionRequest(SdkBaseModel):
    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task sets exist
    in."""

    tasks: Optional[list[str]] = UNSET
    """A list of up to 100 task IDs or full ARN entries."""


class GetTaskProtectionRequestDict(TypedDict):
    cluster: str
    tasks: NotRequired[list[str]]
