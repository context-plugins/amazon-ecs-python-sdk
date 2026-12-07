from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_alarm_configuration import DaemonAlarmConfiguration, DaemonAlarmConfigurationDict


class DaemonDeploymentConfiguration(SdkBaseModel):
    drain_percent: Optional[float] = Field(default=UNSET, alias="drainPercent")
    """The percentage of container instances to drain simultaneously during a daemon deployment. Valid values are
    between 0.0 and 100.0."""

    alarms: Optional[DaemonAlarmConfiguration] = UNSET
    bake_time_in_minutes: Optional[int] = Field(default=UNSET, alias="bakeTimeInMinutes")
    """The amount of time (in minutes) to wait after a successful deployment step before proceeding. This allows time to
    monitor for issues before continuing. The default value is 0."""


class DaemonDeploymentConfigurationDict(TypedDict):
    drain_percent: NotRequired[float]
    alarms: NotRequired[DaemonAlarmConfigurationDict]
    bake_time_in_minutes: NotRequired[int]
