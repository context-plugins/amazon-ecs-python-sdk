from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_capacity_provider import DaemonCapacityProvider, DaemonCapacityProviderDict


class DaemonRevisionDetail(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the daemon revision."""

    capacity_providers: Optional[list[DaemonCapacityProvider]] = Field(default=UNSET, alias="capacityProviders")
    """The capacity providers associated with this daemon revision."""

    total_running_count: Optional[int] = Field(default=UNSET, alias="totalRunningCount")
    """The total number of daemon tasks running for this revision."""

    total_without_daemon_count: Optional[int] = Field(default=UNSET, alias="totalWithoutDaemonCount")
    """The total number of instances running without the daemon task for this revision, across all capacity providers.
    These instances aren't included in totalRunningCount."""


class DaemonRevisionDetailDict(TypedDict):
    arn: NotRequired[str]
    capacity_providers: NotRequired[list[DaemonCapacityProviderDict]]
    total_running_count: NotRequired[int]
    total_without_daemon_count: NotRequired[int]
