from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanaryConfiguration(SdkBaseModel):
    canary_percent: Optional[float] = Field(default=UNSET, alias="canaryPercent")
    """The percentage of production traffic to shift to the new service revision during the canary phase. Valid values
    are multiples of 0.1 from 0.1 to 100.0. The default value is 5.0."""

    canary_bake_time_in_minutes: Optional[int] = Field(default=UNSET, alias="canaryBakeTimeInMinutes")
    """The amount of time in minutes to wait during the canary phase before shifting the remaining production traffic to
    the new service revision. Valid values are 0 to 1440 minutes (24 hours). The default value is 10."""


class CanaryConfigurationDict(TypedDict):
    canary_percent: NotRequired[float]
    canary_bake_time_in_minutes: NotRequired[int]
