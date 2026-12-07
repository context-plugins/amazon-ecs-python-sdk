from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.overall_status import OverallStatusOrStr
from .instance_health_check_result import InstanceHealthCheckResult, InstanceHealthCheckResultDict


class ContainerInstanceHealthStatus(SdkBaseModel):
    overall_status: Optional[OverallStatusOrStr] = Field(default=UNSET, alias="overallStatus")
    """The overall health status of the container instance. This is an aggregate status of all container instance health
    checks."""

    details: Optional[list[InstanceHealthCheckResult]] = UNSET
    """An array of objects representing the details of the container instance health status."""


class ContainerInstanceHealthStatusDict(TypedDict):
    overall_status: NotRequired[OverallStatusOrStr]
    details: NotRequired[list[InstanceHealthCheckResultDict]]
