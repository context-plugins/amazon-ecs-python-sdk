from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinearConfiguration(SdkBaseModel):
    step_percent: Optional[float] = Field(default=UNSET, alias="stepPercent")
    """The percentage of production traffic to shift in each step during a linear deployment. Valid values are multiples
    of 0.1 from 3.0 to 100.0. The default value is 10.0."""

    step_bake_time_in_minutes: Optional[int] = Field(default=UNSET, alias="stepBakeTimeInMinutes")
    """The amount of time in minutes to wait between each traffic shifting step during a linear deployment. Valid values
    are 0 to 1440 minutes (24 hours). The default value is 6. This bake time is not applied after reaching 100 percent
    traffic."""


class LinearConfigurationDict(TypedDict):
    step_percent: NotRequired[float]
    step_bake_time_in_minutes: NotRequired[int]
